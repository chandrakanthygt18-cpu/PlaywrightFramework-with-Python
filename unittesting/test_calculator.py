import unittest
from calculator import addition

class TestCalculator(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(addition(2, 3), 5)

    def test_add_functionally_2_negative_numbers(self):
        self.assertEqual(addition(-2, -5), -7)
        self.assertEqual(addition(-5, -5), -10)
        self.assertEqual(addition(-5, -15), -20)
        self.assertNotEqual(addition(5, 5), 20)



