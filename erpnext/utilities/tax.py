import frappe
from frappe import _
from frappe.utils import flt

from erpnext.utilities.discount import apply_discount


def apply_tax(amount: float, tax_rate: float = 0, precision: int = 2) -> float:
	"""Return `amount` with `tax_rate` (percentage, >= 0) added, rounded to `precision`."""
	amount = flt(amount)
	tax_rate = flt(tax_rate)

	if amount < 0:
		frappe.throw(_("Amount cannot be negative"))

	if tax_rate < 0:
		frappe.throw(_("Tax Rate cannot be negative"))

	return flt(amount * (1 + tax_rate / 100), precision)


def get_net_amount(
	amount: float, discount_percentage: float = 0, tax_rate: float = 0, precision: int = 2
) -> float:
	"""Apply the discount first, then tax on the discounted amount."""
	discounted = apply_discount(amount, discount_percentage, precision)
	return apply_tax(discounted, tax_rate, precision)
