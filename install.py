#def create_default_shop_types():
#    from frappe import get_doc
#    default_types = ["Stall", "Walk-through", "Normal"]
#    
#    for type_name in default_types:
#        if not frappe.db.exists("Shop Type", type_name):
#            doc = get_doc({
#                "doctype": "Shop Type",
#                "name": type_name,
#                "enabled": 1
#            })
#            doc.insert(ignore_permissions=True)
