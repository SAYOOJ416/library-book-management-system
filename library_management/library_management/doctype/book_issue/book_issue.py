# Copyright (c) 2026, SK and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document
from frappe.model.document import Document
from frappe.utils import nowdate, add_days, getdate

class BookIssue(Document):
	def validate(self):
			if self.is_new():
				self.validate_member_active()
				self.validate_book_is_available()
				self.validate_borrow_limit()
				self.validate_no_overdue_books()
				self.set_due_date()
				self.status = "Issued"
				


	def on_update(self):
		if self.status == "Issued":
			frappe.db.set_value("Library Book", self.book, "status", "Issued")

	def validate_member_active(self):
		is_active = frappe.db.get_value("Library Member", self.member, "active")
		if not is_active:
			frappe.throw(_("Member {0} is inactive and cannot borrow books.").format(self.member))

	def validate_book_is_available(self):
		status = frappe.db.get_value("Library Book", self.book, "status")

		if status != "Available":
			frappe.throw(_("Book {0} is currently not available.").format(self.book))

	def validate_borrow_limit(self):
		max_books = frappe.db.get_single_value("Library Settings", "max_books_per_member") or 3
		current_count = frappe.db.count(
						"Book Issue",
						{
							"member": self.member,
							"status": "Issued"
						}
					  )
		if current_count >= max_books:
			frappe.throw(_("Member {0} already has {1} books issued maximum allowed.").format(self.member, max_books))
	
	def validate_no_overdue_books(self):
		has_overdue = frappe.db.exists("Book Issue",
								 {"member": self.member,
		  						  "status": "Issued",
								  "due_date": ["<", nowdate()],
		},
		)
		if has_overdue:
			frappe.throw(_("Member {0} has an overdue book. Please return it before issuing another.").format(self.member))



	def set_due_date(self):
		loan_period = frappe.db.get_value("Library Book", self.book, "loan_period") or 14
		self.due_date = add_days(self.issue_date or nowdate(), loan_period)

	@frappe.whitelist()
	def return_book(self):
		if self.status == "Returned":
			frappe.throw(_("This book already been returned."))

		self.return_date = nowdate()
		self.fine_amount = self.calculate_fine()
		self.status = "Returned"
		self.save()

		frappe.db.set_value("Library Book", self.book, "status", "Available")
		return self.fine_amount
	

	def calculate_fine(self):
		fine_per_day = frappe.db.get_single_value("Library Settings", "fine_per_day") or 0
		due = getdate(self.due_date)
		returned = getdate(self.return_date)

		if returned > due:
			days_late = (returned - due).days
			return days_late * fine_per_day
		return 0


@frappe.whitelist()
def return_book(name=None):
    name = (
        name
        or frappe.form_dict.get("name")
        or frappe.form_dict.get("docname")
    )

    if not name:
        frappe.throw(_("Book Issue name is required."))

    doc = frappe.get_doc("Book Issue", name)
    return doc.return_book()