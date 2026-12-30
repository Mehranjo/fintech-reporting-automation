import unittest
from report import aggregate


class Payments(unittest.TestCase):
    row = ("a", "2026-01-01", "Atlas", "paid", "100")

    def test_duplicate(self):
        self.assertEqual(aggregate([self.row]*2)[0][2:], (1, 1, "100.00", 100))

    def test_conflict(self):
        with self.assertRaises(ValueError):
            aggregate([self.row, (*self.row[:-1], "200")])

    def test_failed(self):
        self.assertEqual(aggregate([(*self.row[:3], "failed", "100")])[0][-1], 0)
