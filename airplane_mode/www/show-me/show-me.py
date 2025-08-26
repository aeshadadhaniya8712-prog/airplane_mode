import frappe

def get_context(context):
    # Read color from query parameter
    context.color = frappe.form_dict.color or "black"
    return context
