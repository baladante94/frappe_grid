import frappe
from frappe.utils import add_days, nowdate, flt

@frappe.whitelist(allow_guest=True)
def get_projects():
    # Added error handling to return empty list instead of crashing
    try:
        return frappe.db.get_list("Project",
            fields=[
                "name", "project_name", "status", "priority", 
                "percent_complete", "expected_end_date", "estimated_costing",
                "project_type", "department", "modified"
            ],
            order_by="modified desc",
            ignore_permissions=True
        )
    except Exception:
        return []

@frappe.whitelist(allow_guest=True)
def get_link_options(doctype):
    if not doctype: return []
    try:
        return frappe.db.get_list(doctype, pluck="name", ignore_permissions=True, limit=100)
    except Exception:
        return []

@frappe.whitelist(allow_guest=True)
def create_link_option(doctype, value):
    """
    Universally create a simple DocType record by forcing the Name.
    This fixes the 'Project Type' creation issue.
    """
    if not doctype or not value: return
    
    if frappe.db.exists(doctype, value):
        return value
        
    try:
        # Create a new doc
        doc = frappe.new_doc(doctype)
        # Force the name/ID to be the value (e.g. "Internal")
        doc.name = value 
        # Also set a few common fields just in case
        if hasattr(doc, 'project_type'): doc.project_type = value
        if hasattr(doc, 'department_name'): doc.department_name = value
        
        doc.insert(ignore_permissions=True)
        return doc.name
    except Exception as e:
        frappe.log_error(f"Grid Create Error: {str(e)}")
        return None

@frappe.whitelist(allow_guest=True)
def update_project_cell(name, field, value):
    """
    Update a cell and return the CONFIRMED value from DB
    """
    if not name: return {"status": "error"}
    
    try:
        doc = frappe.get_doc("Project", name)
        
        # Ensure numbers are saved as numbers
        if field in ["percent_complete", "estimated_costing"]:
            value = flt(value)
            
        doc.set(field, value)
        doc.save(ignore_permissions=True)
        
        # Return the actual saved value to sync frontend
        return {"status": "success", "value": doc.get(field)}
    except Exception as e:
        return {"status": "error", "message": str(e)}

@frappe.whitelist(allow_guest=True)
def create_project(project_name):
    if not project_name: return
    doc = frappe.get_doc({
        "doctype": "Project",
        "project_name": project_name,
        "status": "Open",
        "priority": "Medium",
        "percent_complete": 0,
        "expected_end_date": add_days(nowdate(), 14)
    })
    doc.insert(ignore_permissions=True)
    return doc.name