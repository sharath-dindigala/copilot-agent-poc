import unittest
from multiply_list import multiply_list

class TestMultiplyList(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(multiply_list([]), 1)
    def test_single(self):
        self.assertEqual(multiply_list([5]), 5)
    def test_multiple(self):
        self.assertEqual(multiply_list([1, 2, 3]), 6)
    def test_zero(self):
        self.assertEqual(multiply_list([1, 0, 3]), 0)
    def test_negative(self):
        self.assertEqual(multiply_list([-1, 2, 3]), -6)
    def test_large(self):
        self.assertEqual(multiply_list([2]*10), 1024)

if __name__ == "__main__":
    unittest.main()
