import unittest

from discount import apply


class DiscountTest(unittest.TestCase):
    def test_ten_percent(self):
        self.assertEqual(apply(100, 10), 90)

    def test_limit(self):
        self.assertEqual(apply(100, 20), 80)
        with self.assertRaises(ValueError):
            apply(100, 21)


if __name__ == "__main__":
    unittest.main()
