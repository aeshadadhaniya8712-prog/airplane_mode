import frappe
from frappe import _

#@frappe.whitelist(allow_guest=True)  # Only logged-in users can call
#def get_shops():
#    shops = frappe.get_all(
#        "Shop",
#        fields=[ "shop_name", "shop_type", "shop_number"]
#    )
#    return shops
#
#
#import frappe
#
#@frappe.whitelist(allow_guest=True)
#def create_shop(shop_name):
#    """
#    Create a new Shop record.
#    """
#    #if not frappe.db.exists("Shop Type", shop_type):
#        #frappe.throw(f"Shop Type '{shop_type}' does not exist")
#
#    shop = frappe.get_doc({
#        "doctype": "Shop",
#        "shop_name": shop_name
#    
#    })
#    shop.insert()
#    frappe.db.commit()
#    return shop.as_dict()
#
#@frappe.whitelist(allow_guest=True)
#def create_shop_lead(shop_name,shop_number):
#    doc = frappe.new_doc("Shop Lead")
#    doc.shop_name = shop_name
#    doc.shop_number = shop_number
#    doc.insert(ignore_permissions=True)
#    frappe.db.commit()
# 
#    return {
#        "status": "success",
#        "message": _("Your interest has been recorded.")
#    }






# @frappe.whitelist(allow_guest=True)  # ← This allows API access
# def create_shop(shop_name, shop_type):
#     doc = frappe.get_doc({
#         "doctype": "Shop",
#         "shop_name": shop_name,
#         "shop_type": shop_type
#     })
#     doc.insert(ignore_permissions=True)
#     frappe.db.commit()  # ← Commit the changes
#     return doc.as_dict()




# @frappe.whitelist(allow_guest=True)  
# def create_shop(shop_name, shop_type):
#     doc = frappe.get_doc({
#         "doctype": "Shop",
#         "shop_name": shop_name,
#         "shop_type": shop_type
#     })
#     doc.insert(ignore_permissions=True)
#     frappe.db.commit()
#     return doc.as_dict()




@frappe.whitelist(allow_guest=True)
def create_shop(shop_number, shop_name, area=None, status=None, current_tenant=None, contract=None, shop_type=None):
    doc = frappe.get_doc({
        "doctype": "Shop",
        "shop_number": shop_number,
        "shop_name": shop_name,
        "area": area,
        "status": status,
        "current_tenant": current_tenant,
        "contract": contract,
        "shop_type": shop_type
    })
    doc.insert(ignore_permissions=True)
    frappe.db.commit()
    return doc.as_dict()

