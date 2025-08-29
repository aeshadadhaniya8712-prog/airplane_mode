# import frappe

# def execute():
#     for name in ["Stall", "Walk-through", "Normal"]:
#         if not frappe.db.exists("Shop Type", {"shop_type": name}):
#             frappe.get_doc({
#                 "doctype": "Shop Type",
#                 "shop_type": name,
#                 "enabled": 1
#             }).insert()
