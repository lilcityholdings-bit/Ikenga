"""Building blocks for the challenge bank.

Challenge types (graded server-side in grading.py; answers never reach the
browser before the student submits):
  mc      multiple choice
  sort    put each card into the right bin
  order   put steps in the right order
  plan    build a plan from parts; scored against a rubric
  number  type a number (e.g. interest math); right within a tolerance
"""

ITEMS = []
_current = ["money"]


def begin(course_id):
    """Challenges defined after this call belong to this course."""
    _current[0] = course_id


def _add(kind, id, lv, skill, tier, prompt, why, **fields):
    ITEMS.append({"id": id, "type": kind, "level": lv, "skill": skill, "course": _current[0],
                  "tier": tier, "prompt": prompt, "why": why, **fields})


def mc(id, lv, skill, tier, prompt, choices, answer, why):
    _add("mc", id, lv, skill, tier, prompt, why, choices=choices, answer=answer)


def sort(id, lv, skill, tier, prompt, bins, cards, why):
    """cards: list of (text, bin_index)."""
    _add("sort", id, lv, skill, tier, prompt, why, bins=bins,
         cards=[{"text": t, "bin": b} for t, b in cards])


def order(id, lv, skill, tier, prompt, steps, why):
    """steps: in the correct order."""
    _add("order", id, lv, skill, tier, prompt, why, steps=steps)


def plan_builder(id, lv, skill, tier, prompt, slots, why, preview="Your plan"):
    """slots: list of (label, [(option_text, points 0-2), ...])."""
    _add("plan", id, lv, skill, tier, prompt, why, preview=preview,
         slots=[{"label": label, "options": [{"text": t, "pts": p} for t, p in opts]}
                for label, opts in slots])


def number(id, lv, skill, tier, prompt, answer, why, tolerance=0, unit="", prefix=""):
    """Type a number. Right if within `tolerance` of `answer` (finance math, mostly)."""
    _add("number", id, lv, skill, tier, prompt, why, answer=answer, tolerance=tolerance, unit=unit, prefix=prefix)

