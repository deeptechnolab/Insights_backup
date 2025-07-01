app_name = "insights_backup"
app_title = "Insights Backup"
app_publisher = "deep@sanskartechnolab.com"
app_description = "Insights Backup"
app_email = "info@sanskartechnolab.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "insights_backup",
# 		"logo": "/assets/insights_backup/logo.png",
# 		"title": "Insights Backup",
# 		"route": "/insights_backup",
# 		"has_permission": "insights_backup.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/insights_backup/css/insights_backup.css"
# app_include_js = "/assets/insights_backup/js/insights_backup.js"

# include js, css files in header of web template
# web_include_css = "/assets/insights_backup/css/insights_backup.css"
# web_include_js = "/assets/insights_backup/js/insights_backup.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "insights_backup/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "insights_backup/public/icons.svg"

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

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "insights_backup.utils.jinja_methods",
# 	"filters": "insights_backup.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "insights_backup.install.before_install"
# after_install = "insights_backup.install.after_install"

# Uninstallation
# ------------

before_uninstall = "insights_backup.uninstall.cleanup_insights_data"
# after_uninstall = "insights_backup.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "insights_backup.utils.before_app_install"
# after_app_install = "insights_backup.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "insights_backup.utils.before_app_uninstall"
# after_app_uninstall = "insights_backup.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "insights_backup.notifications.get_notification_config"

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

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"insights_backup.tasks.all"
# 	],
# 	"daily": [
# 		"insights_backup.tasks.daily"
# 	],
# 	"hourly": [
# 		"insights_backup.tasks.hourly"
# 	],
# 	"weekly": [
# 		"insights_backup.tasks.weekly"
# 	],
# 	"monthly": [
# 		"insights_backup.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "insights_backup.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "insights_backup.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "insights_backup.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["insights_backup.utils.before_request"]
# after_request = ["insights_backup.utils.after_request"]

# Job Events
# ----------
# before_job = ["insights_backup.utils.before_job"]
# after_job = ["insights_backup.utils.after_job"]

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
# 	"insights_backup.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

fixtures = [
    {"dt": "Insights Workbook"},
    {"dt": "Insights Chart v3"},
    {"dt": "Workspace", "filters": [["title", "=", "Dashboards"]]},
    {"dt": "Insights Query v3"},
    {"dt": "Insights Dashboard v3"},
    # {"dt":"Insights Dashboard Chart v3"},
    # {"dt":"Insights Alert"},
    {"dt": "Insights Data Source v3"},
    # {"dt":"Insights Settings"},
    # {"dt":"Insights Table Import Log"},
    # {"dt":"Insights User Invitation"},
    # {"dt":"Insights Team"},
    # {"dt":"Insights Table v3"},
    # {"dt":"Insights Resource Permission"},
    # {"dt":"Insights Query Execution Log"},
    # {"dt":"Insights Chart"},
    # {"dt":"Insights Notebook Page"},
    # {"dt":"Insights Query"},
    # {"dt":"Insights Query Result"},
    # {"dt":"Insights Dashboard Item"},
    # {"dt":"Insights Table Link"},
    # {"dt":"Insights Query Transform"},
    # {"dt":"Insights Table"},
    # {"dt":"Insights Query Variable"},
    # {"dt":"Insights Dashboard"},
    # {"dt":"Insights Notebook"},
    # {"dt":"Insights Table Import"},
    {"dt": "Insights Data Source"},
    # {"dt":"Insights Team Member"},
    # {"dt":"Insights Query Chart"},
    # {"dt":"Insights Table Column"},
    # {"dt":"Insights Query Column"},
    # {"dt":"Insights Query Table"},
]

# fixtures = [
#     {
#         "doctype": "Insights Workbook",
#         "filters": [["name", "like", "Workbook-%"]],
#     },
#     {
#         "doctype": "Insights Chart v3",
#         "filters": [["workbook", "like", "Workbook-%"]],
#     },
#     {
#         "doctype": "Insights Query v3",
#         "filters": [["workbook", "like", "Workbook-%"]],
#     },
#     {
#         "doctype": "Insights Data Source v3",
#     },
#     {
#         "doctype": "Insights Data Source",
#     },
#     {
#         "doctype": "Workspace",
#         "filters": [["title", "=", "Dashboards"]],
#     },
# ]
