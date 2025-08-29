import frappe
from frappe import _

# Dashboard config for Airport DocType
def get_airport_dashboard(data):
    return {
        "fieldname": "airport",   # must match Link field in Shop DocType
        "transactions": [
            {
                "label": _("Shops"),
                "items": ["Shop"]
            }
        ]
    }

# Optional: helper to return shop counts for indicators
@frappe.whitelist()
def get_airport_stats(airport_name):
    total = frappe.db.count("Shop", {"airport": airport_name})
    occupied = frappe.db.count("Shop", {"airport": airport_name, "status": "Occupied"})
    available = frappe.db.count("Shop", {"airport": airport_name, "status": "Available"})
    return {
        "total": total,
        "occupied": occupied,
        "available": available
    }
