# Copyright (c) 2025, sanskar techno lab and contributors
# For license information, please see license.txt

import frappe
from frappe.website.website_generator import WebsiteGenerator

from frappe.model.document import Document

class AirplaneFlight(Document):
    pass

    def on_submit(self):
        self.status = "Completed"


