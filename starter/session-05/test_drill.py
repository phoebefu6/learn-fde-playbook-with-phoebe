import copy
import importlib
import json
import os
import unittest
from pathlib import Path

NAME = os.environ.get("DRILL", "drill")
drill = importlib.import_module(NAME)
SETTINGS = {"all clinics": {"lines": 2, "ask_by": "phone", "must_have": {"scan": ["signature", "weight"], "specialist": ["signature"]}},
            "North": {}, "South": {"ask_by": "email", "must_have": {"scan": ["phone number"]}}}


def letter(id, clinic="North", wants="scan", received="2027-02-01", has=()):
    return {"id": id, "clinic": clinic, "wants": wants, "received": received, "has": list(has)}


class Settings(unittest.TestCase):
    def test_own_values_on_top(self):
        before = copy.deepcopy(SETTINGS)
        self.assertEqual(drill.settings_for("North", SETTINGS), SETTINGS["all clinics"])
        self.assertEqual(drill.settings_for("South", SETTINGS),
                         {"lines": 2, "ask_by": "email", "must_have": {"scan": ["phone number"], "specialist": ["signature"]}})
        self.assertEqual(SETTINGS, before)

    def test_a_typing_mistake_is_found(self):
        with self.assertRaisesRegex(ValueError, "unknown setting: ask-by"):
            drill.settings_for("West", {**SETTINGS, "West": {"ask-by": "email"}})
        with self.assertRaises(KeyError):
            drill.settings_for("East", SETTINGS)


class Lists(unittest.TestCase):
    def test_missing(self):
        rules = SETTINGS["all clinics"]
        self.assertEqual(drill.missing(letter("L-1"), rules), ["signature", "weight"])
        self.assertEqual(drill.missing(letter("L-1", wants="specialist", has=["signature"]), rules), [])

    def test_call_list(self):
        letters = [letter("L-1", received="2027-02-03"), letter("L-2", received="2027-02-01", has=["weight"]), letter("L-3", "South"),
                   letter("L-4", received="2027-02-02", has=["weight", "signature"]), letter("L-5", received="2027-02-04")]
        self.assertEqual(drill.call_list(letters, "North", SETTINGS), ["L-2 by phone: signature", "L-1 by phone: signature, weight"])
        self.assertEqual(drill.call_list(letters, "South", SETTINGS), ["L-3 by email: phone number"])

    def test_a_third_clinic_needs_no_new_code(self):
        real = json.loads((drill.HERE / "settings.json").read_text())
        real["Station View"] = {"ask_by": "post", "lines": 1}
        self.assertEqual(drill.call_list([letter("L-9", "Station View", "specialist")], "Station View", real), ["L-9 by post: phone number, signature"])
        text = Path(drill.__file__).read_text()
        self.assertFalse([name for name in ("Mill Lane", "Orchard Road") if name in text])


class Use(unittest.TestCase):
    def test_weekly_use(self):
        rows = [{"day": d, "clinic": "North", "on_list": a, "called": b} for d, a, b in (("2027-01-18", "2", "2"), ("2027-01-22", "8", "3"), ("2027-01-25", "4", "1"))]
        self.assertEqual(drill.weekly_use(rows), {"North": {"2027-01-18": 0.5, "2027-01-25": 0.25}})

    def test_falling(self):
        self.assertEqual(drill.falling({"North": {"2027-01-18": 0.8, "2027-01-25": 0.4}, "South": {"2027-01-25": 0.3, "2027-01-18": 0.9}}), ["South"])


if __name__ == "__main__":
    unittest.main()
