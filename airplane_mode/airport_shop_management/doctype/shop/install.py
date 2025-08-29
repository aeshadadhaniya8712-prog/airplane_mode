#import frappe
#
#def after_install():
#    default_types = ["Stall", "Walk-through", "Normal"]
#    for t in default_types:
#        if not frappe.db.exists("Shop Type", t):
#            doc = frappe.get_doc({
#                "doctype": "Shop Type",
#                "shop_type_name": t,
#                "enabled": 1
#            })
#            doc.insert()
