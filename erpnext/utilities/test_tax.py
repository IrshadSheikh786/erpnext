import frappe

from erpnext.tests.utils import ERPNextTestSuite
from erpnext.utilities.tax import apply_tax, get_net_amount


class TestTax(ERPNextTestSuite):
	def test_apply_tax(self):
		self.assertEqual(apply_tax(1000, 18), 1180)
		self.assertEqual(apply_tax(99.99, 5), 104.99)

	def test_no_tax(self):
		self.assertEqual(apply_tax(500), 500)

	def test_net_amount_discount_then_tax(self):
		# 1000 - 10% = 900, then + 18% = 1062
		self.assertEqual(get_net_amount(1000, discount_percentage=10, tax_rate=18), 1062)

	def test_invalid_inputs(self):
		self.assertRaises(frappe.ValidationError, apply_tax, -1, 10)
		self.assertRaises(frappe.ValidationError, apply_tax, 100, -5)
