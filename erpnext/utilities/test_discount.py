import frappe

from erpnext.tests.utils import ERPNextTestSuite
from erpnext.utilities.discount import apply_discount


class TestDiscount(ERPNextTestSuite):
	def test_apply_discount(self):
		self.assertEqual(apply_discount(1000, 10), 900)
		self.assertEqual(apply_discount(99.99, 33.33), 66.66)

	def test_no_discount(self):
		self.assertEqual(apply_discount(500), 500)

	def test_full_discount(self):
		self.assertEqual(apply_discount(500, 100), 0)

	def test_invalid_inputs(self):
		self.assertRaises(frappe.ValidationError, apply_discount, -1, 10)
		self.assertRaises(frappe.ValidationError, apply_discount, 100, -5)
		self.assertRaises(frappe.ValidationError, apply_discount, 100, 101)
