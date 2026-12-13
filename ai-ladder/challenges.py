"""Shared building blocks for every course's challenge bank.

Challenge types (graded server-side in grading.py; answers never reach the
browser before the student submits):
  mc      multiple choice
  sort    put each card into the right bin
  order   put steps in the right order
  spot    tap every false sentence in a passage
  prompt  build something from parts (a prompt, a plan); scored against a rubric
  teach   label training examples, then a real nearest-neighbour model trained
          on YOUR labels is tested on examples it has never seen
  tune    pick a learning rate; watch gradient descent converge or blow up
  number  type a number (e.g. interest math); right within a tolerance
"""

ITEMS = []
_current = ["ai"]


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


def spot(id, lv, skill, tier, prompt, sentences, why):
    """sentences: list of (text, is_true)."""
    _add("spot", id, lv, skill, tier, prompt, why,
         sentences=[{"text": t, "true": ok} for t, ok in sentences])


def prompt_builder(id, lv, skill, tier, prompt, slots, why, preview="Your prompt"):
    """slots: list of (label, [(option_text, points 0-2), ...])."""
    _add("prompt", id, lv, skill, tier, prompt, why, preview=preview,
         slots=[{"label": label, "options": [{"text": t, "pts": p} for t, p in opts]}
                for label, opts in slots])


def teach(id, lv, skill, tier, prompt, classes, train, test, why):
    """train/test: list of (display_text, feature_vector, true_class_index)."""
    _add("teach", id, lv, skill, tier, prompt, why, classes=classes,
         train=[{"text": t, "x": x, "y": y} for t, x, y in train],
         test=[{"text": t, "x": x, "y": y} for t, x, y in test])


def tune(id, lv, skill, tier, prompt, start, target, steps, why):
    _add("tune", id, lv, skill, tier, prompt, why, start=start, target=target, steps=steps)



def number(id, lv, skill, tier, prompt, answer, why, tolerance=0, unit="", prefix=""):
    """Type a number. Right if within `tolerance` of `answer` (finance math, mostly)."""
    _add("number", id, lv, skill, tier, prompt, why, answer=answer, tolerance=tolerance, unit=unit, prefix=prefix)

