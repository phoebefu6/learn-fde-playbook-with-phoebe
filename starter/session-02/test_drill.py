import importlib
import os
import random
import unittest

drill = importlib.import_module(os.environ.get("DRILL", "drill"))


def task(name, who="you", days=(1, 1, 1), after=(), saves=0.0):
    return {"name": name, "who": who, "days": list(days), "after": list(after), "saves": saves}


class OneRun(unittest.TestCase):
    def test_guess_is_near_the_likely_value(self):
        rng = random.Random(1)
        found = [drill.guess(task("a", days=(2, 3, 10)), rng) for _ in range(4000)]
        self.assertTrue(2 <= min(found) and max(found) <= 10)
        self.assertAlmostEqual(sum(found) / 4000, 5.0, delta=0.15)

    def test_you_do_one_task_at_a_time(self):
        self.assertEqual(drill.finish_day([task("a"), task("b")], [2, 3]), 5)

    def test_others_work_at_the_same_time(self):
        self.assertEqual(drill.finish_day([task("a", "them"), task("b")], [4, 3]), 4)

    def test_wait_for_the_tasks_before(self):
        tasks = [task("access", "them"), task("import", after=["access"]), task("check"), task("test", "them", after=["import", "check"])]
        self.assertEqual(drill.finish_day(tasks, [5, 2, 1, 1]), 9)


class ManyRuns(unittest.TestCase):
    def test_simulate_is_sorted_and_repeatable(self):
        tasks = [task("a", days=(1, 2, 6)), task("b", "them", (1, 3, 9))]
        days = drill.simulate(tasks, 200, seed=3)
        self.assertEqual((len(days), days), (200, sorted(days)))
        self.assertEqual(days, drill.simulate(tasks, 200, seed=3))
        self.assertGreater(days[-1], days[0])

    def test_chance(self):
        self.assertEqual(drill.chance([8, 10, 12, 20], 12), 0.75)

    def test_best_release(self):
        must = [task("a", days=(2, 2.001, 2.002)), task("test", "them", (1, 1.001, 1.002), ["a"])]
        ideas = [task("big", days=(9, 9.1, 9.2), saves=5), task("small", days=(1, 1.1, 1.2), saves=1), task("other", days=(2, 2.1, 2.2), saves=2)]
        self.assertEqual(drill.best_release(must, ideas, 7, 0.9), ["small", "other"])
        self.assertEqual(drill.best_release(must, ideas, 1, 0.9), [])


if __name__ == "__main__":
    unittest.main()
