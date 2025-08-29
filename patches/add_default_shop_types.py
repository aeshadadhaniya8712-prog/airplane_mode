
# import frappe

# for name in ["Stall", "Walk-through", "Normal"]:
#     if not frappe.db.exists("Shop Type", {"shop_type_name": name}):
#         frappe.get_doc({
#             "doctype": "Shop Type",
#             "shop_type_name": name,
#             "enabled": 1
#         }).insert()
#         frappe.db.commit()
