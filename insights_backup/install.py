import frappe


def after_install():
    # Step 1: Build a title-to-name mapping from the reinstalled site
    title_to_new_name = {
        d.title: d.name
        for d in frappe.db.get_all("Insights Workbook", fields=["name", "title"])
    }

    # Step 2: List of doctypes and their field that reference Insights Workbook
    linked_doctypes = [
        {"doctype": "Insights Dashboard v3", "field": "insights_workbook"},
        {"doctype": "Insights Chart v3", "field": "insights_workbook"},
        {"doctype": "Insights Query v3", "field": "insights_workbook"},
    ]

    for link in linked_doctypes:
        dt = link["doctype"]
        field = link["field"]

        records = frappe.db.get_all(dt, fields=["name", field])

        for rec in records:
            old_workbook_id = rec.get(field)
            if not old_workbook_id:
                continue

            # Fetch title of the old workbook by its name (only once per unique ID)
            old_title = frappe.db.get_value(
                "Insights Workbook", old_workbook_id, "title"
            )
            if not old_title:
                continue

            # Get new name by title
            new_workbook_id = title_to_new_name.get(old_title)
            if new_workbook_id and new_workbook_id != old_workbook_id:
                # Update the reference
                frappe.db.set_value(dt, rec.name, field, new_workbook_id)
                frappe.db.commit()
