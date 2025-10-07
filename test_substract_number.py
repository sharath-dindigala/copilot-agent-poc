import unittest
from substract_number import substract_number

class TestSubstractNumber(unittest.TestCase):
    def test_positive(self):
        self.assertEqual(substract_number(5, 3), 2)
    def test_negative(self):
        self.assertEqual(substract_number(-2, -3), 1)
    def test_zero(self):
        self.assertEqual(substract_number(0, 0), 0)
    def test_reverse(self):
        self.assertEqual(substract_number(3, 5), -2)
    def test_float(self):
        self.assertAlmostEqual(substract_number(5.5, 2.2), 3.3)

if __name__ == "__main__":
    unittest.main()
