# Copyright (c) 2025, sanskar techno lab and contributors
# For license information, please see license.txt

from frappe.model.document import Document

class WebsiteConfig:
    condition_field = "published"  # or your field name
    page_title_field = "title"     # optional

class AirplaneFlight(Document):
    website = WebsiteConfig



