import importlib
import os
import unittest

import daily_list

drill = importlib.import_module(os.environ.get("DRILL", "drill"))
LETTERS = daily_list.load()
FACTS = {"letters": 3, "since": "1 February", "next": "16:00"}


def letter(id, received, answered=""):
    return {"id": id, "received": received, "missing": "signature", "answered": answered}


class Repair(unittest.TestCase):
    def test_january_is_still_older_than_february(self):
        two = [letter("L-2", "01/02/2027"), letter("L-1", "29/01/2027")]
        self.assertEqual([x["id"] for x in drill.call_list(two, "02/02/2027")], ["L-1", "L-2"])

    def test_what_worked_before_still_works(self):
        for day in ("08/01/2027", "15/01/2027", "22/01/2027", "29/01/2027"):
            self.assertEqual(drill.call_list(LETTERS, day), daily_list.call_list(LETTERS, day))

    def test_answered_letters_and_length(self):
        many = [letter(f"L-{n}", f"{n:02d}/01/2027", "20/01/2027" if n == 1 else "") for n in range(1, 13)]
        self.assertEqual([x["id"] for x in drill.call_list(many, "21/01/2027")], [f"L-{n}" for n in range(2, 10)])


class Damage(unittest.TestCase):
    def test_left_out(self):
        letters = [letter("L-1", "28/01/2027")] + [letter(f"L-{n}", "01/02/2027") for n in range(2, 11)]
        self.assertEqual(drill.left_out(letters, "02/02/2027"), ["L-1"])
        self.assertEqual(drill.left_out(letters, "31/01/2027"), [])

    def test_bad_days(self):
        letters = [letter("L-1", "28/01/2027", "03/02/2027")] + [letter(f"L-{n}", "01/02/2027") for n in range(2, 11)]
        self.assertEqual(drill.bad_days(letters, "28/01/2027", "04/02/2027"), {"01/02/2027": ["L-1"], "02/02/2027": ["L-1"]})


class Message(unittest.TestCase):
    def test_a_good_message(self):
        text = "Since 1 February, the call list has left out 3 letters. Please call them first. I will write again at 16:00."
        self.assertEqual(drill.check_message(text, FACTS), [])

    def test_a_bad_message(self):
        self.assertEqual(drill.check_message("We fixed a BUG.", FACTS),
                         ["say how many letters", "say since when", "say when you will write again", "no computer words"])
        self.assertEqual(drill.check_message("3 letters since 1 February, next news 16:00 " + "very " * 80, FACTS), ["too long"])


if __name__ == "__main__":
    unittest.main()
