import frappe
from frappe import _
from frappe.utils import flt


def apply_discount(amount: float, discount_percentage: float = 0, precision: int = 2) -> float:
	"""Return `amount` after applying `discount_percentage` (0-100), rounded to `precision`."""
	amount = flt(amount)
	discount_percentage = flt(discount_percentage)

	if amount < 0:
		frappe.throw(_("Amount cannot be negative"))

	if not 0 <= discount_percentage <= 100:
		frappe.throw(_("Discount Percentage must be between 0 and 100"))

	return flt(amount * (1 - discount_percentage / 100), precision)
