import importlib
import os
import unittest
from datetime import datetime

drill = importlib.import_module(os.environ.get("DRILL", "drill"))


def at(day, hour=9):
    return datetime(2026, 11, day, hour)


def row(letter, time, step):
    return {"letter": letter, "time": time, "step": step, "note": ""}


SHORT = {"received": at(2), "typed": at(3), "booked": at(5)}
LONG = {"received": at(2), "typed": at(4), "asked": at(5), "complete": at(15), "booked": at(16)}


class Reading(unittest.TestCase):
    def test_both_ways_to_write_a_time(self):
        self.assertEqual(drill.read_time("2026-11-02 09:30"), datetime(2026, 11, 2, 9, 30))
        self.assertEqual(drill.read_time("02/11/2026 09:30"), datetime(2026, 11, 2, 9, 30))

    def test_clean_names_in_any_order(self):
        rows = [row("A", "05/11/2026 09:00", "Booked "), row("B", "2026-11-03 09:00", "received"),
                row("A", "03/11/2026 09:00", "typed in"), row("A", "2026-11-02 09:00", "received")]
        self.assertEqual(drill.timelines(rows), {"A": SHORT, "B": {"received": at(3)}})

    def test_a_step_saved_twice_counts_once(self):
        rows = [row("A", "05/11/2026 09:00", "TYPED"), row("A", "03/11/2026 09:00", "Typed")]
        self.assertEqual(drill.timelines(rows), {"A": {"typed": at(3)}})


class Counting(unittest.TestCase):
    def test_waits_skip_steps_that_did_not_happen(self):
        self.assertEqual(drill.waits(SHORT), {"typed": 1.0, "booked": 2.0})
        self.assertEqual(drill.waits(LONG), {"typed": 2.0, "asked": 1.0, "complete": 10.0, "booked": 1.0})

    def test_average_leaves_out_open_letters(self):
        lines = {"A": SHORT, "B": LONG, "C": {"received": at(1), "typed": at(20)}}
        self.assertAlmostEqual(drill.average_days(lines), 8.5)

    def test_average_without_one_wait(self):
        lines = {"A": SHORT, "B": LONG}
        self.assertAlmostEqual(drill.average_days(lines, "typed"), 7.0)
        self.assertAlmostEqual(drill.average_days(lines, "complete"), 3.5)

    def test_open_letters_longest_first(self):
        lines = {"A": SHORT, "B": {"received": at(10), "typed": at(11)}, "C": {"received": at(1), "asked": at(3)}}
        self.assertEqual(drill.still_open(lines, at(21)), [("C", "asked", 20.0), ("B", "typed", 11.0)])


if __name__ == "__main__":
    unittest.main()
