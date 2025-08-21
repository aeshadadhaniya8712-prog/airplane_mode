# Copyright (c) 2025, sanskar techno lab and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class AirplaneTicket(Document):
    def before_save(self):
        # Ensure status always has a default
        if not self.status:
            self.status = "Booked"

    def get_indicator(self):
        """Status color mapping for list view"""
        status_colors = {
            "Booked": "gray",
            "Checked-In": "purple",
            "Boarded": "green"
        }
        return (self.status, status_colors.get(self.status, "blue"), "status")

