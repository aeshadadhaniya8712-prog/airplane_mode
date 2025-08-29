#import frappe
#
#def get_context(context):
#    context.no_cache = 1
#    context.flights = frappe.get_all(
#        "Airplane Flight",
#        filters={"is_published": 1},
#        fields=[
#            "name", "route", "origin", "destination",
#            "departure_time", "duration"
#        ],
#        order_by="departure_time asc"
#    )
