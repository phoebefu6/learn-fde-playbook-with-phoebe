"""Session 2 drill: how often would your plan be ready in time?

plan.json holds the work that must be done, and seven more ideas from the manager. Each task has three guesses
in working days: if all goes well, most likely, and if it goes badly. All tasks and numbers are constructed.

One worked answer. Try drill.py first. To run the tests against this file:
    DRILL=solution python3 -m unittest -v
Brackenhall Clinics is a constructed example.
"""
from __future__ import annotations

import json
import random
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).parent
DEADLINE = 15  # working days: from day 6 to day 20
ENOUGH = 0.80  # ready in time in at least 80% of the runs


def guess(task: dict, rng: random.Random) -> float:
    """One possible length for this task. task["days"] is [best, likely, worst].

    Use rng.triangular(low, high, mode). Careful: the likely value comes last there.
    """
    best, likely, worst = task["days"]
    return rng.triangular(best, worst, likely)


def finish_day(tasks: list[dict], lengths: list[float]) -> float:
    """The day when everything is done, if the tasks take these lengths. Work through the tasks in order.

    A task starts when every task in its "after" list is done. If "who" is "you", it also waits until you are free:
    you can do only one task at a time. Tasks of "them" can run at the same time as yours. No "after" means [].
    """
    done, free = {}, 0.0
    for task, length in zip(tasks, lengths):
        start = max([done[name] for name in task.get("after", [])], default=0.0)
        if task["who"] == "you":
            start = max(start, free)
            free = start + length
        done[task["name"]] = start + length
    return max(done.values())


def simulate(tasks: list[dict], times: int = 1000, seed: int = 7) -> list[float]:
    """Run the plan many times with new guesses. Return all finish days, smallest first. Same seed, same answer."""
    rng = random.Random(seed)
    return sorted(finish_day(tasks, [guess(task, rng) for task in tasks]) for _ in range(times))


def chance(days: list[float], deadline: float) -> float:
    """The share of runs that are ready on or before the deadline, from 0 to 1."""
    return sum(day <= deadline for day in days) / len(days)


def best_release(must: list[dict], ideas: list[dict], deadline: float, enough: float) -> list[str]:
    """Names of the ideas to add: the group that saves the most days, and is still ready often enough.

    Try every group of ideas, also the empty one. Put the ideas before the last task, which is the nurse's test,
    and let that test wait for them too. If two groups save the same, take the one that is ready more often.
    """
    options = []
    for size in range(len(ideas) + 1):
        for group in combinations(ideas, size):
            names = [idea["name"] for idea in group]
            ready = chance(simulate(with_ideas(must, group)), deadline)
            if ready >= enough:
                options.append((sum(idea["saves"] for idea in group), ready, names))
    return max(options)[2] if options else []


# ---- given: you do not need to change this part ----
with_ideas = lambda must, group: [*must[:-1], *group, {**must[-1], "after": must[-1].get("after", []) + [i["name"] for i in group]}]

if __name__ == "__main__":
    plan = json.loads((HERE / "plan.json").read_text())
    must, ideas = plan["must"], plan["ideas"]
    likely = finish_day(must, [task["days"][1] for task in must])
    days = simulate(must)
    print(f"only the musts, if every guess is right: day {likely:.1f}")
    print(f"only the musts, 1,000 runs: ready in {chance(days, DEADLINE):.0%}. Half are ready by day {days[499]:.1f}, 9 of 10 by day {days[899]:.1f}\n")
    print(f"{'add one idea':<34}{'ready':>6}{'days saved':>12}")
    for idea in ideas:
        print(f"{idea['name']:<34}{chance(simulate(with_ideas(must, [idea])), DEADLINE):>6.0%}{idea['saves']:>12.1f}")
    print(f"{'all seven':<34}{chance(simulate(with_ideas(must, ideas)), DEADLINE):>6.0%}{sum(i['saves'] for i in ideas):>12.1f}")
    chosen = best_release(must, ideas, DEADLINE, ENOUGH)
    group = [i for i in ideas if i["name"] in chosen]
    print(f"\nfirst release: the musts + {' + '.join(chosen) or 'nothing'}")
    print(f"ready in {chance(simulate(with_ideas(must, group)), DEADLINE):.0%} of the runs, saves about {sum(i['saves'] for i in group):.1f} days for each letter")
