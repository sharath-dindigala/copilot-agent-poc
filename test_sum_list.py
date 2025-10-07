import unittest
from sum_list import sum_list

class TestSumList(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(sum_list([]), 0)
    def test_single(self):
        self.assertEqual(sum_list([5]), 5)
    def test_multiple(self):
        self.assertEqual(sum_list([1, 2, 3]), 6)
    def test_negative(self):
        self.assertEqual(sum_list([-1, -2, 3]), 0)
    def test_large(self):
        self.assertEqual(sum_list(list(range(100))), sum(range(100)))

if __name__ == "__main__":
    unittest.main()
