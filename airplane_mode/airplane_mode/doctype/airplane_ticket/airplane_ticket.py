# Copyright (c) 2025, sanskar techno lab and contributors
# For license information, please see license.txt

import frappe
import random
from frappe.model.document import Document
 
 
class AirplaneTicket(Document):
    def before_save(self):
 
        total = self.flight_price or 0
 
        if self.get("add_ons"):
            for addon in self .add_ons:
                total += addon.amount or 0
 
        self.total_amount = total

        def before_insert(self):
 
         if not self.seat:
            self.seat = self.get_next_available_seat()
 
        if not self.route:
            self.route = f"{self.airplane.lower()}-{self.source_airport_code.lower()}-to-{self.destination_airport_code.lower()}-{frappe.generate_hash(length=6)}"
 
 
    def get_next_available_seat(self):
 
        seat_letters = ["A", "B", "C", "D", "E"]
 
        while True:
            seat_number = random.randint(1,99)
            seat_letter = random.choice(seat_letters)
            seat = f"{seat_number}{seat_letter}"
 
            exists = frappe.db.exists(
                "Airplane Ticket",
                {"flight": self.flight,"seat": seat}
            )
 
            if not exists:
                return seat  


import frappe
from frappe.model.document import Document

class AirplaneTicket(Document):
    pass

import frappe
from frappe.model.document import Document

class AirplaneFlight(Document):
    def on_submit(self):
        self.status = "Completed"



import frappe
from frappe.model.document import Document

class AirplaneTicket(Document):
    def validate(self):
        self.check_airplane_capacity()

    def check_airplane_capacity(self):
        # Make sure airplane is selected
        if not self.airplane:
            return

        # Step 1: Get airplane capacity
        airplane = frappe.get_doc("Airplane", self.airplane)
        capacity = airplane.capacity

        # Step 2: Count existing tickets for this airplane
        ticket_count = frappe.db.count("Airplane Ticket", {
            "airplane": self.airplane,
            "docstatus": ["<", 2],  # Count Draft & Submitted tickets, exclude Cancelled
            "name": ["!=", self.name]  # Exclude self when editing
        })

        # Step 3: Throw error if overbooked
        if ticket_count >= capacity:
            frappe.throw(
                f"Cannot create ticket. The airplane '{self.airplane}' has only {capacity} seats, and all are booked."
            )



