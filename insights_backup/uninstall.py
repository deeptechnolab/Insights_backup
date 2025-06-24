import frappe

def cleanup_insights_data():
    doctype_list = [
        "Insights Workbook",
        "Insights Dashboard v3",
        "Insights Alert",
        "Insights Dashboard Chart v3",
        "Insights Data Source v3",
        "Insights Chart v3",
        "Insights Query v3",
        "Insights Settings",
        "Insights Table Import Log",
        "Insights User Invitation",
        "Insights Team",
        "Insights Table v3",
        "Insights Resource Permission",
        "Insights Query Execution Log",
        "Insights Table Link v3",
        "Insights Chart",
        "Insights Notebook Page",
        "Insights Query",
        "Insights Query Result",
        "Insights Dashboard Item",
        "Insights Table Link",
        "Insights Query Transform",
        "Insights Table",
        "Insights Query Variable",
        "Insights Dashboard",
        "Insights Notebook",
        "Insights Table Import",
        "Insights Data Source",
        "Insights Team Member",
        "Insights Query Chart",
        "Insights Table Column",
        "Insights Query Column",
        "Insights Query Table",
    ]

    for dt in doctype_list:
        try:
            frappe.db.delete(dt)
            frappe.db.commit()
            frappe.logger().info(f"Deleted data from Doctype: {dt}")
        except Exception as e:
            frappe.logger().error(f"Failed to delete from {dt}: {e}")
