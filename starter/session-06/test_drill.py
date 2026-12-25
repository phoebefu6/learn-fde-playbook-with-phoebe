import importlib
import os
import unittest

drill = importlib.import_module(os.environ.get("DRILL", "drill"))


class PartOne(unittest.TestCase):
    def test_times(self):
        self.assertEqual([drill.to_minutes(t) for t in ("8:05", "12:00")], [485, 720])
        self.assertEqual([drill.to_text(m) for m in (485, 720)], ["8:05", "12:00"])

    def test_empty_day_and_exact_fit(self):
        self.assertEqual(drill.first_free([], 30), "8:00")
        self.assertEqual(drill.first_free([("8:00", "9:00"), ("9:30", "12:00")], 30), "9:00")

    def test_any_order(self):
        self.assertEqual(drill.first_free([("10:00", "11:00"), ("8:00", "9:45")], 30), "11:00")

    def test_a_short_booking_inside_a_long_one(self):
        self.assertEqual(drill.first_free([("8:00", "10:00"), ("8:30", "9:00")], 30), "10:00")

    def test_no_room(self):
        self.assertIsNone(drill.first_free([("8:00", "11:45")], 30))
        self.assertEqual(drill.first_free([("8:00", "11:30")], 30), "11:30")


class PartTwo(unittest.TestCase):
    def test_part_two(self):
        a = {"name": "A", "clean": 10, "booked": [("8:00", "9:00"), ("9:45", "11:00")]}
        self.assertEqual(drill.first_scanner([a], 25), ("A", "9:10"))
        self.assertEqual(drill.first_scanner([a], 30), ("A", "11:10"))
        self.assertEqual(drill.first_scanner([a], 50), ("A", "11:10"))
        self.assertIsNone(drill.first_scanner([a], 55))

    def test_part_two_choice(self):
        a = {"name": "A", "clean": 30, "booked": [("8:00", "9:45")]}
        b = {"name": "B", "clean": 5, "booked": [("8:00", "9:55")]}
        c = {"name": "C", "clean": 0, "booked": [("8:00", "10:00")]}
        self.assertEqual(drill.first_scanner([a, c, b], 20), ("C", "10:00"))
        self.assertIsNone(drill.first_scanner([], 20))


if __name__ == "__main__":
    unittest.main()
