app_name = "nmtg"
app_title = "NMTG"
app_publisher = "Hybrowlabs"
app_description = "NMTG customization"
app_email = "pragati@mail.hybrowlabs.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "nmtg",
# 		"logo": "/assets/nmtg/logo.png",
# 		"title": "NMTG",
# 		"route": "/nmtg",
# 		"has_permission": "nmtg.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/nmtg/css/nmtg.css"

# include js, css files in header of web template
# web_include_css = "/assets/nmtg/css/nmtg.css"
# web_include_js = "/assets/nmtg/js/nmtg.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "nmtg/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "nmtg/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# automatically load and sync documents of this doctype from downstream apps
# importable_doctypes = [doctype_1]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "nmtg.utils.jinja_methods",
# 	"filters": "nmtg.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "nmtg.install.before_install"
# after_install = "nmtg.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "nmtg.uninstall.before_uninstall"
# after_uninstall = "nmtg.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "nmtg.utils.before_app_install"
# after_app_install = "nmtg.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "nmtg.utils.before_app_uninstall"
# after_app_uninstall = "nmtg.utils.after_app_uninstall"

# Build
# ------------------
# To hook into the build process

# after_build = "nmtg.build.after_build"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "nmtg.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# Document Events
# ---------------
# Hook on document methods and events


# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"nmtg.tasks.all"
# 	],
# 	"daily": [
# 		"nmtg.tasks.daily"
# 	],
# 	"hourly": [
# 		"nmtg.tasks.hourly"
# 	],
# 	"weekly": [
# 		"nmtg.tasks.weekly"
# 	],
# 	"monthly": [
# 		"nmtg.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "nmtg.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "nmtg.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "nmtg.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "nmtg.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["nmtg.utils.before_request"]
# after_request = ["nmtg.utils.after_request"]

# Job Events
# ----------
# before_job = ["nmtg.utils.before_job"]
# after_job = ["nmtg.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"nmtg.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []

doctype_js = {
    "Item": "public/js/item.js",
    "Lead": "public/js/lead.js",
    "Customer": "public/js/customer.js",
    "Item Group": "public/js/item_group.js",
    "Material Request": "public/js/material_request.js",
    "Purchase Receipt": "public/js/purchase_receipt.js",
    "Quality Inspection": "public/js/quality_inspection.js",
    "Purchase Order": "public/js/purchase_order.js",
    "Supplier": "public/js/supplier.js",
    "Supplier Quotation": "public/js/supplier_quotation.js",
    "Request for Quotation": "public/js/request_for_quotation.js",
    "Opportunity": "public/js/opportunity.js",
    "Prospect": "public/js/prospect.js",
    "Quotation": "public/js/quotation.js",
    "Sales Order": "public/js/sales_order.js",
    "Sales Invoice": "public/js/sales_invoice.js",
    "Delivery Note": "public/js/delivery_note.js",
    "Work Order": "public/js/work_order.js",
    "Payment Request": "public/js/payment_request.js",
    "Payment Entry": "public/js/payment_entry.js",
    "Purchase Invoice": "public/js/purchase_invoice.js",
    "Leave Application": "public/js/leave_application.js",
    "Address": "public/js/address.js",
    "Interview Feedback": "public/js/interview_feedback.js",
    "Employee Onboarding": "public/js/employee_onboarding.js",
    "Job Card": "public/mfg_js/job_card.js",
    "Employee":"public/js/employee.js"
}

override_doctype_class = {
    "Item": "nmtg.override.item.CustomItem",
    "Purchase Receipt": "nmtg.override.purchase_receipt.CustomPurchaseReceipt",
    "Opportunity": "nmtg.override.opportunity.CustomOpportunity",
    "Customer": "nmtg.override.customer.CustomCustomer",
    "Leave Application": "nmtg.override.leave_application.CustomLeaveApplication",
    "Payment Request": "nmtg.override.payment_request.CustomPaymentRequest", 
    "Job Card": "nmtg.override.mfg_py.job_card.CustomJobCard",   
    "Stock Entry": "nmtg.override.mfg_py.stock_entry.CustomStockEntry",
    "Quotation": "nmtg.override.quotation.NMTGQuotation",
}

doctype_list_js = {
    # "Quality Inspection": "public/js/quality_inspection_listview.js",
    "Third Party Quality Inspection":"nmtg/doctype/third_party_quality_inspection/third_party_quality_inspection_listview.js"    
}

doc_events = {
    "Quality Inspection": {
        "validate": [
            "nmtg.override.api.compute_row_status",
            "nmtg.override.api.update_parent_status",
            "nmtg.override.api.validate_heat_range_vs_sample_size",
        ],
        "on_submit": [
            "nmtg.override.quality_inspection.on_submit",
            "nmtg.override.quality_inspection.update_purchase_receipt_qty",
        ],
    },

    "Supplier Quotation": {
        "before_submit": "nmtg.override.api.validate_quality_category_before_submit",
        "before_validate": "nmtg.override.supplier_quotation.handle_transportation_item",
        "validate": "nmtg.override.supplier_quotation.copy_header_fields_to_items",
    },
    "Supplier": {
        "validate": "nmtg.override.supplier.validate",
    },
    "Lead": {
        "validate":[ "nmtg.override.api.validate_lead",
                     "nmtg.override.address_lead_sync.lead_validate",],
        "on_update": "nmtg.override.address_lead_sync.lead_on_update",
    },
    "Supplier Audit": {
        "on_submit": "nmtg.override.supplier.update_supplier_next_audit_date",
    },
    "Customer": {
        # "validate": "nmtg.override.api.set_custom_dealer",
          "validate": "nmtg.override.customer_dealer.validate_dealer_customers",
        "on_update": "nmtg.override.customer_dealer.sync_custom_dealer",
        # "before_validate": "nmtg.override.customer.set_sales_team_allocation",
    },
    "Opportunity": {
        "before_insert": "nmtg.override.opportunity.set_contact_recipient_emails",
        "validate": "nmtg.override.opportunity.set_contact_recipient_emails",
    },

    "Quotation": {
        "before_insert": "nmtg.override.api.reset_role_assigned_on_create_from_opportunity",
        "validate": ["nmtg.override.quotation.set_customer_ref_codes",
                "nmtg.override.quotation.validate_dealer_remark",]

    },
    "Sales Order": {
        "before_insert": "nmtg.override.api.reset_role_assigned_on_create_from_so",
        "on_update_after_submit": "nmtg.override.api.sync_customer_requirements_to_work_order",
        "validate": "nmtg.override.api.set_customer_ref_codes_so",
        "before_validate": "nmtg.override.customer.filter_sales_team_by_address",
    },
    "Sales Invoice": {
        "before_insert": "nmtg.override.api.reset_role_assigned_on_create_from_si",
    },
    "Delivery Note": {
        "before_insert": "nmtg.override.api.reset_role_assigned_on_create_from_dn",
    },
    "Work Order": {
        "before_insert": "nmtg.override.api.copy_customer_requirements_to_wo",
    },
    "Purchase Receipt": {
        "validate": "nmtg.override.api.set_mr_creator",
        # on_update also runs during submit, before on_submit,
        # so Inward Qty records exist when the SLE sync runs
        "on_update": "nmtg.override.purchase_receipt.create_inward_qty_entries",
        "on_submit": "nmtg.override.purchase_receipt.sync_qty_in_numbers_to_sle",
        "on_update_after_submit": "nmtg.override.purchase_receipt.create_inward_qty_entries",
        "on_cancel": [
            "nmtg.override.purchase_receipt.sync_qty_in_numbers_to_sle",
            "nmtg.override.purchase_receipt.remove_inward_qty_entries",
        ],
        "on_trash": "nmtg.override.purchase_receipt.remove_inward_qty_entries",
    },
    "Material Request": {
        "validate": "nmtg.nmtg.doctype.projection_order.projection_order.set_projection_order",
        "after_insert": "nmtg.nmtg.doctype.projection_order.projection_order.set_projection_order_reference",
        "on_cancel": "nmtg.nmtg.doctype.projection_order.projection_order.clear_projection_order_reference",
        "on_trash": "nmtg.nmtg.doctype.projection_order.projection_order.clear_projection_order_reference",
    },
    "Sales Person": {
        "validate": "nmtg.override.sales_person.validate_sales_person_weightage",
    },
    "Leave Application": {
        "before_validate": "nmtg.override.leave_application.validate_short_leave",
    },
    "Address": {
        "before_naming": "nmtg.override.api.set_state_in_title",
        "validate": "nmtg.override.address_lead_sync.address_validate",
        "on_update": "nmtg.override.address_lead_sync.address_on_update",
    },
    "Payment Request": {
        "on_submit": "nmtg.override.payment_request.send_proforma_invoice_email",
    },
     "Stock Entry": {
        "on_cancel": "nmtg.override.mfg_py.stock_entry.on_cancel_reset",
        "on_trash": "nmtg.override.mfg_py.stock_entry.on_trash_reset",
    },
    "Employee Onboarding": {
        "on_submit": "nmtg.nmtg.doctype.new_employee_joinee.new_employee_joinee.create_new_employee_joinee",
    },
    "Employee": {
        "before_insert": "nmtg.nmtg.doctype.new_employee_joinee.new_employee_joinee.set_employment_type_from_job_applicant",
        "after_insert": "nmtg.nmtg.doctype.new_employee_joinee.new_employee_joinee.link_back_to_joinee",
    },
  
}


scheduler_events = {
    "monthly": [
        "nmtg.nmtg.doctype.supplier_performance_summary.supplier_performance_summary.create_monthly_supplier_performance"
    ],
    "daily": [
        "nmtg.override.supplier.send_due_supplier_audit_reminders",
        "nmtg.nmtg.doctype.supplier_registration_form.supplier_registration_form.send_certificate_expiry_reminders",
        "nmtg.nmtg.doctype.compliance_form_management.compliance_form_management.send_compliance_notifications"
    ],
    "cron": {
        "0 1 1 * *": ["nmtg.override.leave_application.allocate_short_leave"],
        "0 2 1 * *": ["nmtg.override.leave_credit.credit_monthly_leave"],
        "0 3 1 1 *": ["nmtg.override.leave_credit.encash_casual_leave"],
        "0 8 * * *": ["nmtg.override.employee_birthday.send_birthday_emails"],
    },
      "hourly": [
        "nmtg.override.biometrics_integration_script.fetch_and_send_data"
    ]
}

fixtures = [

    {
        "dt": "Property Setter",
        "filters": [
            ["doc_type", "=", "Supplier"],
            ["field_name", "=", "supplier_type"],
            ["property", "=", "options"]
        ]
    },

    {
        "dt": "Translation",
        "filters": [
            ["language", "=", "en"],
            ["source_text", "in", ["Enquiry", "Purchase Receipt"]]
        ]
    },

    {
        "dt": "Inventory Dimension",
        "filters": [
            ["name", "=", "Inward Qty"]
        ]
    },

    # ---- Leave dashboard ----
    {
        "dt": "Custom HTML Block",
        "filters": [["name", "=", "My Leave Dashboard"]]
    },
       {
        "dt": "Workspace",
        "filters": [["name", "=", "Leaves"]]
    },

    # ---- Expense approval workflow ----
    {
        "dt": "Workflow State",
        "filters": [["name", "in", [
            "Draft", "Pending HOD Approval", "Pending HR Approval",
            "Approved", "Rejected"
        ]]]
    },
    {
        "dt": "Workflow Action Master",
        "filters": [["name", "in", ["Submit for Approval", "Submit to Approval", "Approve", "Reject"]]]
    },
    {
        "dt": "Workflow",
        "filters": [["name", "in", ["Expense Approval", "Leave Approval"]]]
    },
    {
        "dt": "Notification",
        "filters": [["name", "in", [
            "Expense Approved - Accounts Manager",
            "Leave Submitted - HOD",
            "Leave Approved by HOD - HR Manager"
        ]]]
    },

]

jinja = {
    "methods": [
        "nmtg.override.api.get_formatted_size"
    ]
}

# override_doctype_dashboards = {
    
#     "Material Request":
#         "nmtg.override.api.get_dashboard_data",
# }
override_whitelisted_methods = {
    "erpnext.accounts.doctype.payment_request.payment_request.make_payment_request":
        "nmtg.override.payment_request.make_payment_request",
    "erpnext.crm.doctype.opportunity.opportunity.make_quotation":
        "nmtg.override.opportunity.make_quotation",
    "erpnext.crm.doctype.opportunity.opportunity.make_request_for_quotation":
        "nmtg.override.opportunity.make_request_for_quotation",
    "erpnext.crm.doctype.opportunity.opportunity.make_supplier_quotation":
        "nmtg.override.opportunity.make_supplier_quotation",
}