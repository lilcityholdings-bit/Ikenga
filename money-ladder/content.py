"""The course, its grade bands, and the challenge bank.

The content lives in course_money.py. This module indexes it; the rest of
the app reads courses, skills, and challenges from here. The engine supports
more than one course, but the product has a single focus: financial literacy.
"""
import challenges
import course_money

LEVELS = [
    {"id": 0, "grades": "Grades K-2", "ages": "5-8"},
    {"id": 1, "grades": "Grades 3-5", "ages": "8-11"},
    {"id": 2, "grades": "Grades 6-8", "ages": "11-14"},
    {"id": 3, "grades": "Grades 9-12", "ages": "14-18"},
    {"id": 4, "grades": "College, years 1-2", "ages": "18+"},
    {"id": 5, "grades": "College, years 3-4 (Bachelor's)", "ages": "20+"},
]

COURSES = {}
for _mod in (course_money,):
    assert len(_mod.LEVEL_NAMES) == len(LEVELS)
    COURSES[_mod.ID] = {"id": _mod.ID, "name": _mod.NAME, "icon": _mod.ICON, "blurb": _mod.BLURB,
                        "level_names": _mod.LEVEL_NAMES, "skills": _mod.SKILLS,
                        "skill_ids": [s["id"] for s in _mod.SKILLS],
                        "lessons": getattr(_mod, "LESSONS", [])}
DEFAULT_COURSE = course_money.ID

ITEMS = challenges.ITEMS
ITEMS_BY_ID = {it["id"]: it for it in ITEMS}
assert len(ITEMS_BY_ID) == len(ITEMS), "challenge ids must be unique across courses"
SKILL_COURSE = {sid: c["id"] for c in COURSES.values() for sid in c["skill_ids"]}
assert len(SKILL_COURSE) == sum(len(c["skill_ids"]) for c in COURSES.values()), "skill ids must be unique"


def skill_ids(course):
    return COURSES[course]["skill_ids"]


def items(course):
    return [it for it in ITEMS if it["course"] == course]


def _checkin_items(course, level):
    """One fixed challenge per skill at this level (prefer the mid-difficulty one).

    Check-ins use the same questions every time, so a before/after comparison
    measures learning rather than which questions a student happened to draw.
    These challenges are kept out of normal practice for that band, so students
    can't simply memorize them between check-ins.
    """
    out = []
    for sk in skill_ids(course):
        cands = sorted((it for it in items(course) if it["level"] == level and it["skill"] == sk),
                       key=lambda it: (it["tier"] != 2, it["id"]))
        out.append(cands[0]["id"])
    return out


CHECKIN_IDS = {(c, lv["id"]): _checkin_items(c, lv["id"]) for c in COURSES for lv in LEVELS}
REPORT_REASONS = {"wrong": "The answer seems wrong",
                  "confusing": "The question is confusing",
                  "reading": "Too hard to read for my grade"}
