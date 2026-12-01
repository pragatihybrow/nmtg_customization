import email
from unittest.mock import patch

import frappe
from frappe.email.email_body import get_email
from frappe.tests import IntegrationTestCase
from frappe.utils import getdate

from nmtg.override import employee_birthday as eb

TODAY = "2026-11-30"


def _emp(name, dob, company_email="x@example.com"):
	return frappe._dict(name=name, date_of_birth=getdate(dob), company_email=company_email)


class TestIsBirthday(IntegrationTestCase):
	def test_same_month_day_any_year(self):
		self.assertTrue(eb.is_birthday("1990-11-30", "2026-11-30"))

	def test_other_day_or_month(self):
		self.assertFalse(eb.is_birthday("1990-11-29", "2026-11-30"))
		self.assertFalse(eb.is_birthday("1990-12-30", "2026-11-30"))

	def test_empty_dob(self):
		self.assertFalse(eb.is_birthday(None, "2026-11-30"))

	def test_feb_29_wished_on_feb_28_in_non_leap_year(self):
		self.assertTrue(eb.is_birthday("1992-02-29", "2026-02-28"))

	def test_feb_29_not_wished_on_feb_28_in_leap_year(self):
		self.assertFalse(eb.is_birthday("1992-02-29", "2028-02-28"))
		self.assertTrue(eb.is_birthday("1992-02-29", "2028-02-29"))

	def test_feb_28_birthday_not_doubled(self):
		# a real 28 Feb birthday still matches on 28 Feb; 29 Feb is not matched on 1 Mar
		self.assertTrue(eb.is_birthday("1992-02-28", "2026-02-28"))
		self.assertFalse(eb.is_birthday("1992-02-29", "2026-03-01"))


class TestBirthdayAssets(IntegrationTestCase):
	def test_image_is_shipped_with_app(self):
		image = eb.get_birthday_image()
		self.assertEqual(image["filename"], eb.IMAGE_FILENAME)
		self.assertTrue(image["filecontent"].startswith(b"\xff\xd8"))  # JPEG magic

	def test_embedded_image_becomes_cid_part_in_mime(self):
		"""The <img embed=...> must turn into a cid: image attached to the mail."""
		# the mail builder needs an outgoing account; none is configured on test sites
		with patch(
			"frappe.email.email_body.EmailAccount.find_outgoing",
			return_value=frappe._dict(default_sender="hr@example.com"),
		):
			msg = get_email(
				recipients=["a@example.com"],
				sender="hr@example.com",
				subject="Happy Birthday",
				formatted="<p>Dear A</p>" + eb.get_image_html(),
				inline_images=[eb.get_birthday_image()],
			).as_string()

		parsed = email.message_from_string(msg)
		images = [p for p in parsed.walk() if p.get_content_maintype() == "image"]
		self.assertEqual(len(images), 1)

		cid = images[0]["Content-ID"].strip("<>")
		html = next(
			p.get_payload(decode=True).decode()
			for p in parsed.walk()
			if p.get_content_type() == "text/html"
		)
		self.assertIn(f"cid:{cid}", html)
		self.assertNotIn("embed=", html)


class TestSendBirthdayEmails(IntegrationTestCase):
	def setUp(self):
		self.template = frappe._dict(
			subject="Happy Birthday, {{ employee_name }}",
			response_="<p>Dear {{ employee_name }} of {{ company }}</p>",
		)
		self.sent = []

	def _run(self, employees, contexts=None, template=None):
		contexts = contexts or {}

		def fake_context(name):
			return contexts.get(name, {"employee_name": name, "company": "NMTG"})

		with (
			patch.object(eb, "nowdate", return_value=TODAY),
			patch.object(eb.frappe, "get_all", return_value=employees),
			patch.object(eb.frappe, "get_doc", return_value=template or self.template),
			patch.object(eb, "get_email_context", side_effect=fake_context),
			patch.object(eb, "send_email", side_effect=lambda **kw: self.sent.append(kw) or (True, None)),
		):
			eb.send_birthday_emails()

	def test_sends_only_to_todays_birthdays_with_company_email(self):
		self._run(
			[
				_emp("E1", "1990-11-30"),
				_emp("E2", "1991-11-29"),
				_emp("E3", "1992-11-30", company_email=None),
			]
		)
		self.assertEqual([s["reference_name"] for s in self.sent], ["E1"])

	def test_mail_content_and_image(self):
		self._run([_emp("E1", "1990-11-30", "e1@example.com")])
		(mail,) = self.sent
		self.assertEqual(mail["recipients"], ["e1@example.com"])
		self.assertEqual(mail["subject"], "Happy Birthday, E1")
		self.assertIn("Dear E1 of NMTG", mail["message"])
		self.assertIn(f'embed="{eb.IMAGE_FILENAME}"', mail["message"])
		self.assertEqual(mail["inline_images"][0]["filename"], eb.IMAGE_FILENAME)
		self.assertEqual(mail["reference_doctype"], "Employee")

	def test_html_template_variant_is_used(self):
		tpl = frappe._dict(subject="S", response_="<b>html {{ employee_name }}</b>")
		self._run([_emp("E1", "1990-11-30")], template=tpl)
		self.assertIn("<b>html E1</b>", self.sent[0]["message"])

	def test_one_failure_does_not_stop_others(self):
		def boom(name):
			if name == "E1":
				raise ValueError("bad")
			return {"employee_name": name, "company": "NMTG"}

		with (
			patch.object(eb, "nowdate", return_value=TODAY),
			patch.object(
				eb.frappe,
				"get_all",
				return_value=[_emp("E1", "1990-11-30"), _emp("E2", "1990-11-30")],
			),
			patch.object(eb.frappe, "get_doc", return_value=self.template),
			patch.object(eb, "get_email_context", side_effect=boom),
			patch.object(eb.frappe, "log_error") as log_error,
			patch.object(eb, "send_email", side_effect=lambda **kw: self.sent.append(kw) or (True, None)),
		):
			eb.send_birthday_emails()

		self.assertEqual([s["reference_name"] for s in self.sent], ["E2"])
		log_error.assert_called_once()

	def test_missing_template_is_logged_not_raised(self):
		with (
			patch.object(eb, "nowdate", return_value=TODAY),
			patch.object(eb.frappe, "get_all", return_value=[_emp("E1", "1990-11-30")]),
			patch.object(eb.frappe, "get_doc", side_effect=frappe.DoesNotExistError),
			patch.object(eb.frappe, "log_error") as log_error,
			patch.object(eb, "send_email") as send,
		):
			eb.send_birthday_emails()

		send.assert_not_called()
		log_error.assert_called_once()

	def test_no_birthdays_does_not_load_template(self):
		with (
			patch.object(eb, "nowdate", return_value=TODAY),
			patch.object(eb.frappe, "get_all", return_value=[_emp("E2", "1991-01-01")]),
			patch.object(eb.frappe, "get_doc") as get_doc,
		):
			eb.send_birthday_emails()
		get_doc.assert_not_called()


class TestHooks(IntegrationTestCase):
	def test_job_is_scheduled_daily_at_8(self):
		from nmtg import hooks

		self.assertIn(
			"nmtg.override.employee_birthday.send_birthday_emails",
			hooks.scheduler_events["cron"]["0 8 * * *"],
		)
