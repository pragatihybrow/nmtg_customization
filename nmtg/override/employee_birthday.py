import calendar

import frappe
from frappe.utils import getdate, nowdate

from nmtg.override.email_utils import send_email

# Maintained on the site (Email Template doctype), not in this app.
EMAIL_TEMPLATE = "Employee Birthday"

# Shipped with the app; appended to every birthday email as an inline image.
IMAGE_FILENAME = "birthday_image.jpeg"
IMAGE_ALT = "Happy Birthday"


def is_birthday(dob, on_date):
	"""True if `dob` falls on `on_date` (month/day). 29 Feb birthdays are
	wished on 28 Feb in non-leap years."""
	if not dob:
		return False

	dob = getdate(dob)
	on_date = getdate(on_date)

	if (dob.month, dob.day) == (on_date.month, on_date.day):
		return True

	return (
		(dob.month, dob.day) == (2, 29)
		and (on_date.month, on_date.day) == (2, 28)
		and not calendar.isleap(on_date.year)
	)


def get_birthday_employees(on_date):
	employees = frappe.get_all(
		"Employee",
		filters={"status": "Active", "date_of_birth": ["is", "set"]},
		fields=["name", "date_of_birth", "company_email"],
	)
	return [e for e in employees if is_birthday(e.date_of_birth, on_date)]


def get_birthday_image():
	"""Inline image payload understood by frappe.sendmail(inline_images=...)."""
	path = frappe.get_app_path("nmtg", "public", "images", IMAGE_FILENAME)
	with open(path, "rb") as f:
		return {"filename": IMAGE_FILENAME, "filecontent": f.read()}


def get_image_html():
	# `embed` (not `src`) makes Frappe swap in the cid: of the inline image
	return (
		f'<p><img embed="{IMAGE_FILENAME}" alt="{IMAGE_ALT}" '
		'style="max-width:100%;height:auto;display:block;"></p>'
	)


def get_email_context(employee_name):
	return frappe.get_doc("Employee", employee_name).as_dict()


def send_birthday_emails():
	"""Daily scheduler job (see hooks.scheduler_events): wish every active
	employee whose birthday is today, using the "Employee Birthday" Email Template."""
	employees = [e for e in get_birthday_employees(nowdate()) if e.company_email]
	if not employees:
		return

	try:
		template = frappe.get_doc("Email Template", EMAIL_TEMPLATE)
		image = get_birthday_image()
	except Exception:
		frappe.log_error(title="Birthday email setup failed", message=frappe.get_traceback())
		return

	for e in employees:
		try:
			context = get_email_context(e.name)
			send_email(
				recipients=[e.company_email],
				subject=frappe.render_template(template.subject, context),
				message=frappe.render_template(template.response_, context) + get_image_html(),
				reference_doctype="Employee",
				reference_name=e.name,
				inline_images=[image],
				log_title=f"Birthday email failed: {e.name}",
			)
		except Exception:
			# one bad employee/template render must not stop the rest
			frappe.log_error(title=f"Birthday email failed: {e.name}", message=frappe.get_traceback())
