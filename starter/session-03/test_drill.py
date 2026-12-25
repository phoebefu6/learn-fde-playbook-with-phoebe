import importlib
import os
import unittest

drill = importlib.import_module(os.environ.get("DRILL", "drill"))


def letter(id="L-401", patient="P1", received="04/01/2027", wants="knee scan", missing="", changed="05/01/2027"):
    return dict(id=id, patient=patient, received=received, wants=wants, missing=missing, changed=changed)


class Columns(unittest.TestCase):
    def test_other_names_and_another_order(self):
        found = drill.find_columns(["Received", " REFERENCE ", "Fax", "Patient No", "Changed", "Wants", "Missing"])
        self.assertEqual(found, {"received": 0, "id": 1, "patient": 3, "changed": 4, "wants": 5, "missing": 6})

    def test_a_lost_column_stops_the_file(self):
        with self.assertRaisesRegex(ValueError, "no column for: patient, changed"):
            drill.find_columns(["Letter No", "Received", "Wants", "Missing"])


class Rows(unittest.TestCase):
    def test_problems(self):
        self.assertIsNone(drill.problem(letter()))
        self.assertEqual(drill.problem(letter(id="401")), "bad letter number")
        self.assertEqual(drill.problem(letter(patient="")), "no patient number")
        self.assertEqual(drill.problem(letter(received="31/02/2027")), "bad date")
        self.assertEqual(drill.problem(letter(changed="soon")), "bad date")

    def test_every_row_is_good_or_refused(self):
        text = "Letter No,Patient No,Received,Wants,Missing,Changed\nL-401, P1 ,04/01/2027,knee scan,,05/01/2027\nL-402,,04/01/2027,knee scan,,05/01/2027\nL-403,P3\n"
        self.assertEqual(drill.read_export(text), ([letter()], [(3, "no patient number"), (4, "bad date")]))

    def test_the_other_separator(self):
        text = "Reference;Patient No;Received;Wants;Missing;Changed\nL-401;P1;04/01/2027;knee scan, left;;05/01/2027"
        self.assertEqual(drill.read_export(text), ([letter(wants="knee scan, left")], []))


class Saving(unittest.TestCase):
    def test_running_twice_changes_nothing(self):
        store = {}
        self.assertEqual(drill.save(store, [letter(), letter(), letter("L-402")]), {"new": 2, "updated": 0, "same": 1, "older": 0})
        before = dict(store)
        self.assertEqual(drill.save(store, [letter(), letter("L-402")])["same"], 2)
        self.assertEqual(store, before)

    def test_only_a_later_change_wins(self):
        store = {"L-401": letter(missing="phone number", changed="09/01/2027")}
        self.assertEqual(drill.save(store, [letter(changed="05/01/2027")])["older"], 1)
        self.assertEqual(store["L-401"]["missing"], "phone number")
        # 1 February is later than 9 January, although the text "01/02" is smaller than "09/01"
        self.assertEqual(drill.save(store, [letter(changed="01/02/2027")])["updated"], 1)
        self.assertEqual(store["L-401"]["missing"], "")


if __name__ == "__main__":
    unittest.main()
