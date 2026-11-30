import frappe
from frappe.tests import IntegrationTestCase
from frappe.utils import nowdate

from nmtg.nmtg.doctype.new_employee_joinee.new_employee_joinee import (
	create_new_employee_joinee,
	make_employee,
	set_employment_type_from_job_applicant,
)


class FakeOnboarding(frappe._dict):
	"""Minimal stand-in for a submitted Employee Onboarding.

	A real one needs Job Offer, Designation, Project, activities... none of which matter
	here; create_new_employee_joinee only reads a few attributes."""

	def as_dict(self):
		return dict(self)


def make_applicant(employment_type=None):
	doc = frappe.get_doc(
		{
			"doctype": "Job Applicant",
			"applicant_name": "Test Intern",
			"email_id": f"intern-{frappe.generate_hash(length=6)}@example.com",
			"employment_type": employment_type,
		}
	)
	return doc.insert(ignore_permissions=True)


def make_joinee_for(applicant):
	"""Run the real Employee Onboarding on_submit hook and return the joinee it creates."""
	onboarding = FakeOnboarding(
		name=f"EOB-TEST-{frappe.generate_hash(length=6)}",
		job_applicant=applicant.name,
		date_of_joining=nowdate(),
		company="NMTG",
		employee_name="Test Intern",
		date_of_birth="1995-01-01",
		gender="Male",
	)
	# the real onboarding row exists by on_submit time; the joinee links to it
	frappe.get_doc({"doctype": "Employee Onboarding", "name": onboarding.name}).db_insert()
	create_new_employee_joinee(onboarding)
	name = frappe.db.get_value("New Employee Joinee", {"employee_onboarding": onboarding.name})
	return frappe.get_doc("New Employee Joinee", name)


class TestEmploymentTypeField(IntegrationTestCase):
	def test_job_applicant_has_employment_type_link(self):
		df = frappe.get_meta("Job Applicant").get_field("employment_type")
		self.assertIsNotNone(df)
		self.assertEqual((df.fieldtype, df.options, df.label), ("Link", "Employment Type", "Employment Type"))

	def test_joinee_has_employment_type_link(self):
		df = frappe.get_meta("New Employee Joinee").get_field("employment_type")
		self.assertEqual((df.fieldtype, df.options), ("Link", "Employment Type"))

	def test_job_applicant_rejects_unknown_employment_type(self):
		with self.assertRaises(frappe.LinkValidationError):
			make_applicant("No Such Type")


class TestEmploymentTypeFetch(IntegrationTestCase):
	def test_onboarding_copies_type_from_job_applicant_to_joinee(self):
		joinee = make_joinee_for(make_applicant("Intern"))
		self.assertEqual(joinee.employment_type, "Intern")

	def test_joinee_without_applicant_type_stays_empty(self):
		joinee = make_joinee_for(make_applicant(None))
		self.assertFalse(joinee.employment_type)

	def test_employee_created_from_joinee_gets_type(self):
		joinee = make_joinee_for(make_applicant("Intern"))
		employee = make_employee(joinee.name)
		self.assertEqual(employee.employment_type, "Intern")

	def test_type_follows_the_applicant_not_a_default(self):
		joinee = make_joinee_for(make_applicant("Contract"))
		self.assertEqual(make_employee(joinee.name).employment_type, "Contract")

	def test_fallback_fills_type_from_job_applicant(self):
		applicant = make_applicant("Intern")
		employee = frappe.new_doc("Employee")
		employee.job_applicant = applicant.name

		set_employment_type_from_job_applicant(employee)
		self.assertEqual(employee.employment_type, "Intern")

	def test_fallback_never_overwrites_existing_type(self):
		applicant = make_applicant("Intern")
		employee = frappe.new_doc("Employee")
		employee.job_applicant = applicant.name
		employee.employment_type = "Permanent"

		set_employment_type_from_job_applicant(employee)
		self.assertEqual(employee.employment_type, "Permanent")

	def test_fallback_without_job_applicant_is_noop(self):
		employee = frappe.new_doc("Employee")
		set_employment_type_from_job_applicant(employee)
		self.assertFalse(employee.employment_type)

	def test_fallback_is_registered_before_employee_insert(self):
		from nmtg import hooks

		self.assertIn(
			"nmtg.nmtg.doctype.new_employee_joinee.new_employee_joinee.set_employment_type_from_job_applicant",
			hooks.doc_events["Employee"]["before_insert"],
		)


class TestEmployeeActionsButton(IntegrationTestCase):
	"""The button itself is client-side; these pin the wiring that makes it load."""

	def test_employee_script_is_loaded(self):
		from nmtg import hooks

		self.assertEqual(hooks.doctype_js["Employee"], "public/js/employee.js")

	def test_button_is_intern_only_and_does_nothing_yet(self):
		path = frappe.get_app_path("nmtg", "public", "js", "employee.js")
		with open(path) as f:
			js = f.read()

		self.assertIn("__('Actions')", js)
		self.assertIn("__('Send Internship Policy')", js)
		self.assertIn("employment_type !== 'Intern'", js)
		# no server call until the Internship Policy template exists
		self.assertNotIn("frappe.call", js)
