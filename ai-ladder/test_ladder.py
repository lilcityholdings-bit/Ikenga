#!/usr/bin/env python3
"""Tests for AI Ladder: content integrity, grading, ratings, and the HTTP API.

  python3 test_ladder.py
"""
import json
import os
import random
import sqlite3
import threading
import unittest
import urllib.error
import urllib.request

os.environ["QUIET"] = "1"

import content
import grading
import rating
import server


def perfect_response(item, view, state):
    """What a student who knows everything would submit for this served view."""
    k = item["type"]
    if k == "mc":
        return state["perm"].index(item["answer"])
    if k == "sort":
        return [item["cards"][i]["bin"] for i in state["perm"]]
    if k == "order":
        return [state["perm"].index(i) for i in range(len(item["steps"]))]
    if k == "spot":
        return [i for i, s in enumerate(item["sentences"]) if not s["true"]]
    if k == "prompt":
        out = []
        for slot, p in zip(item["slots"], state["perms"]):
            best = max(range(len(slot["options"])), key=lambda j: slot["options"][j]["pts"])
            out.append(p.index(best))
        return out
    if k == "teach":
        return [item["train"][i]["y"] for i in state["perm"]]
    if k == "tune":
        return 0.5
    if k == "number":
        return item["answer"]
    raise AssertionError(k)


class ContentTest(unittest.TestCase):
    def test_ids_unique(self):
        ids = [it["id"] for it in content.ITEMS]
        self.assertEqual(len(ids), len(set(ids)))

    def test_every_level_covers_every_skill(self):
        for course in content.COURSES:
            for lv in content.LEVELS:
                for sk in content.skill_ids(course):
                    n = sum(1 for it in content.items(course) if it["level"] == lv["id"] and it["skill"] == sk)
                    self.assertGreaterEqual(n, 2, f"{course} level {lv['id']} skill {sk} has only {n} challenges")

    def test_items_well_formed(self):
        for it in content.ITEMS:
            with self.subTest(it["id"]):
                self.assertIn(it["skill"], content.skill_ids(it["course"]))
                self.assertIn(it["tier"], (1, 2, 3))
                self.assertTrue(it["prompt"] and it["why"])
                if it["type"] == "mc":
                    self.assertLess(it["answer"], len(it["choices"]))
                    self.assertEqual(len(set(it["choices"])), len(it["choices"]))
                if it["type"] == "sort":
                    for c in it["cards"]:
                        self.assertLess(c["bin"], len(it["bins"]))
                if it["type"] == "spot":
                    self.assertTrue(any(not s["true"] for s in it["sentences"]))
                if it["type"] == "prompt":
                    for s in it["slots"]:
                        self.assertEqual(max(o["pts"] for o in s["options"]), 2)
                if it["type"] == "order":
                    self.assertEqual(len(set(it["steps"])), len(it["steps"]))

    def test_perfect_answers_score_full_marks(self):
        rng = random.Random(1)
        for it in content.ITEMS:
            with self.subTest(it["id"]):
                view, state = grading.serve(it, rng)
                score, _ = grading.grade(it, state, perfect_response(it, view, state))
                self.assertEqual(score, 1.0)

    def test_served_view_never_leaks_answers(self):
        rng = random.Random(2)
        for it in content.ITEMS:
            view, _ = grading.serve(it, rng)
            blob = json.dumps(view)
            for leak in ('"answer"', '"bin"', '"true"', '"pts"', '"x"', '"y"', '"tolerance"'):
                self.assertNotIn(leak, blob, f"{it['id']} leaks {leak}")


class GradingTest(unittest.TestCase):
    def test_teach_learns_from_wrong_labels(self):
        it = content.ITEMS_BY_ID["l0a"]
        _, state = grading.serve(it, random.Random(3))
        # Flip every label: the robot learns the opposite and fails the test.
        wrong = [1 - it["train"][i]["y"] for i in state["perm"]]
        score, fb = grading.grade(it, state, wrong)
        self.assertEqual(score, 0.0)
        self.assertFalse(any(fb["labels_right"]))

    def test_tune_diverges_above_one(self):
        it = content.ITEMS_BY_ID["l4a"]
        self.assertEqual(grading.grade(it, {}, 1.2)[0], 0.0)
        self.assertEqual(grading.grade(it, {}, 0.5)[0], 1.0)
        self.assertLess(grading.grade(it, {}, 0.02)[0], 0.5)

    def test_order_partial_credit(self):
        it = content.ITEMS_BY_ID["r3c"]
        state = {"perm": list(range(6))}
        # Swap two adjacent steps: 14 of 15 pairs still in order.
        score, _ = grading.grade(it, state, [0, 1, 3, 2, 4, 5])
        self.assertAlmostEqual(score, 14 / 15)

    def test_number_tolerance_and_validation(self):
        it = content.ITEMS_BY_ID["mi4a"]  # $10,000 at 7% for 10 years ≈ $19,672, ±$50
        self.assertEqual(grading.grade(it, {}, 19671.51)[0], 1.0)
        self.assertEqual(grading.grade(it, {}, 19700)[0], 1.0)
        self.assertEqual(grading.grade(it, {}, 17000)[0], 0.0)  # simple interest, a classic mistake
        for bad in (None, "19672", True, float("nan"), float("inf"), [1]):
            with self.assertRaises(grading.BadResponse):
                grading.grade(it, {}, bad)

    def test_money_math_answers_are_right(self):
        """Recompute every worked number in the money course from first principles."""
        checks = {"me1a": 5 * 3 * 4, "ms1b": 45 / (10 / 2), "me2a": 12 * 15, "mi2a": 100 * 1.1 ** 2,
                  "mb2a": 500 - 350, "ms3c": 0.2 * 2000, "mc3b": 300 / 1000 * 100, "mi3b": 72 / 8,
                  "me4c": (3200 + 800) / 40, "ms4b": 2500 * 6, "mc4a": 5000 * 0.24 / 12,
                  "mc4c": 200000 * 0.10 / 40000 * 100, "mi4a": 10000 * 1.07 ** 10, "ms5b": 90000 / 20000,
                  "mc5b": 60000 / 48000, "mi5b": 250000 / 0.20, "mb5c": (200000 - 120000) / 200000 * 100,
                  "mc1w": 50 + 5, "ms2x": 100 * 1.03, "mc2w": 200 * 0.10, "mc3w": 1000 * 0.24 / 12,
                  "mc3z": 1500 / 5000 * 100, "ms4x": 4 - 3, "mc5y": 3 / 100 * 100}
        for item_id, truth in checks.items():
            with self.subTest(item_id):
                it = content.ITEMS_BY_ID[item_id]
                self.assertLessEqual(abs(it["answer"] - truth), it["tolerance"] + 1e-6)

    def test_lessons_are_well_formed(self):
        """Lessons point at real skills and levels, and every money level has one on how money or debt works."""
        for cid, c in content.COURSES.items():
            ids = [l["id"] for l in c["lessons"]]
            self.assertEqual(len(ids), len(set(ids)))
            for l in c["lessons"]:
                with self.subTest(l["id"]):
                    self.assertIn(l["skill"], c["skill_ids"])
                    self.assertIn(l["level"], range(len(content.LEVELS)))
                    self.assertGreaterEqual(len(l["slides"]), 3)
                    self.assertTrue(all(isinstance(t, str) and 10 < len(t) < 200 for t in l["slides"]))
        money = content.COURSES["money"]["lessons"]
        for lv in range(len(content.LEVELS)):
            self.assertTrue(any(l["level"] == lv and l["skill"] in ("save", "credit") for l in money), lv)

    def test_bad_responses_rejected(self):
        it = content.ITEMS_BY_ID["p0a"]
        _, state = grading.serve(it, random.Random(4))
        for bad in (None, -1, 99, True, "0", [0]):
            with self.assertRaises(grading.BadResponse):
                grading.grade(it, state, bad)
        with self.assertRaises(grading.BadResponse):
            grading.grade(content.ITEMS_BY_ID["r0b"], {"perm": [3, 2, 1, 0]}, [0, 0, 1, 2])


class RatingTest(unittest.TestCase):
    def test_levels(self):
        for i, base in enumerate(rating.LEVEL_BASE):
            self.assertEqual(rating.level_of(base), i)

    def test_update_direction(self):
        self.assertGreater(rating.update(1000, 0, 1000, 1.0), 1000)
        self.assertLess(rating.update(1000, 0, 1000, 0.0), 1000)
        # Beating a harder challenge earns more than beating an easier one.
        self.assertGreater(rating.update(1000, 0, 1300, 1.0), rating.update(1000, 0, 700, 1.0))

    def test_strong_student_climbs(self):
        r = rating.LEVEL_BASE[0]
        for _ in range(200):
            r = rating.update(r, 50, rating.target_difficulty(r) + 100, 1.0)
        self.assertEqual(rating.level_of(r), 5)


class CalibrationTest(unittest.TestCase):
    def test_fit_recovers_true_difficulty(self):
        rng = random.Random(5)
        true_d = 1300
        ratings = [rng.uniform(900, 1700) for _ in range(4000)]
        scores = [1.0 if rng.random() < rating.expected(r, true_d) else 0.0 for r in ratings]
        self.assertLess(abs(rating.fit_difficulty(ratings, scores) - true_d), 40)

    def test_flagship_money_lessons_stay_in_practice(self):
        """Check-in questions are held out of practice, so the course's core lessons
        (forming an LLC, free EINs, leverage, compounding, business credit) must not be check-ins."""
        held_out = {i for ids in content.CHECKIN_IDS.values() for i in ids}
        for item_id in ("mb3a", "mp3a", "mb4b", "mc4c", "mc4d", "mi4a"):
            self.assertNotIn(item_id, held_out)

    def test_checkin_items_one_per_skill_at_level(self):
        for (course, lv), ids in content.CHECKIN_IDS.items():
            items = [content.ITEMS_BY_ID[i] for i in ids]
            self.assertEqual([it["skill"] for it in items], content.skill_ids(course))
            self.assertTrue(all(it["level"] == lv for it in items))


class ApiTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv, cls.store = server.make_server("127.0.0.1", 0, ":memory:")
        cls.base = f"http://127.0.0.1:{cls.srv.server_address[1]}"
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()

    def call(self, method, path, body=None, headers=None, raw=False):
        data = None if body is None else json.dumps(body).encode()
        req = urllib.request.Request(self.base + path, data=data, method=method, headers=headers or {})
        if data is not None:
            req.add_header("Content-Type", "application/json")
        try:
            with urllib.request.urlopen(req) as r:
                txt = r.read().decode()
                return r.status, (txt if raw else json.loads(txt))
        except urllib.error.HTTPError as e:
            return e.code, json.loads(e.read())

    def perfect(self, code, view):
        item = content.ITEMS_BY_ID[view["id"]]
        with self.store.lock:
            row = self.store.db.execute("SELECT state FROM pending WHERE student_id ="
                                        " (SELECT id FROM students WHERE login_code = ?)", (code,)).fetchone()
        return perfect_response(item, view, json.loads(row["state"]))

    def test_classroom_flow(self):
        st, cls = self.call("POST", "/api/classes", {"name": "Room 12", "band": 1})
        self.assertEqual(st, 201)
        self.assertFalse(self.call("GET", "/api/teacher/class", headers={"X-Teacher-Key": cls["teacher_key"]})[1]["leaderboard"])
        tk = {"X-Teacher-Key": cls["teacher_key"]}

        st, me = self.call("POST", "/api/join", {"join_code": cls["join_code"].lower(), "nickname": "Rocket"})
        self.assertEqual(st, 201)
        self.assertEqual(me["level"], 1)
        sk = {"X-Student-Code": me["login_code"]}
        self.assertEqual(self.call("POST", "/api/join", {"join_code": cls["join_code"], "nickname": "rocket"})[0], 409)

        # Reloading returns the same challenge with the same shuffle.
        v1 = self.call("GET", "/api/next", headers=sk)[1]
        v2 = self.call("GET", "/api/next", headers=sk)[1]
        self.assertEqual(v1, v2)

        # A perfect streak raises the rating and covers every skill.
        skills = set()
        view = v1
        for _ in range(18):
            st, res = self.call("POST", "/api/answer", {"item_id": view["id"], "response": self.perfect(me["login_code"], view)}, sk)
            self.assertEqual(st, 200, res)
            self.assertTrue(res["correct"])
            skills.add(res["skill"])
            view = self.call("GET", "/api/next", headers=sk)[1]
        self.assertEqual(skills, set(content.skill_ids("ai")))
        prof = self.call("GET", "/api/me", headers=sk)[1]
        self.assertGreater(prof["growth"], 50)  # ~85-120 in practice; depends on which items were drawn

        # Answering a challenge that isn't active is refused (no rating farming).
        self.assertEqual(self.call("POST", "/api/answer", {"item_id": "p0a", "response": 0}, sk)[0], 409)

        # Leaderboard is off for this band until the teacher turns it on.
        self.assertEqual(self.call("GET", "/api/leaderboard", headers=sk)[0], 403)
        self.call("PATCH", "/api/teacher/class", {"leaderboard": True}, tk)
        st, board = self.call("GET", "/api/leaderboard", headers=sk)
        self.assertEqual((st, board[0]["nickname"]), (200, "Rocket"))
        self.assertNotIn("login_code", board[0])

        dash = self.call("GET", "/api/teacher/class", headers=tk)[1]
        self.assertEqual(len(dash["students"]), 1)
        st, csv_txt = self.call("GET", "/api/teacher/export.csv", headers=tk, raw=True)
        self.assertIn("Rocket", csv_txt)

        # Another teacher cannot delete this student; the right teacher can.
        other = self.call("POST", "/api/classes", {"name": "Other", "band": 3})[1]
        self.assertEqual(self.call("DELETE", f"/api/teacher/students/{me['id']}",
                                   headers={"X-Teacher-Key": other["teacher_key"]})[0], 404)
        self.assertEqual(self.call("DELETE", f"/api/teacher/students/{me['id']}", headers=tk)[0], 200)
        self.assertEqual(self.call("GET", "/api/me", headers=sk)[0], 401)

    def new_class(self, band=2):
        cls = self.call("POST", "/api/classes", {"name": "Pilot", "band": band})[1]
        return cls, {"X-Teacher-Key": cls["teacher_key"]}

    def new_student(self, cls, nick):
        me = self.call("POST", "/api/join", {"join_code": cls["join_code"], "nickname": nick})[1]
        return me, {"X-Student-Code": me["login_code"]}

    def answer_perfectly(self, me, sk):
        view = self.call("GET", "/api/next", headers=sk)[1]
        return view, self.call("POST", "/api/answer", {"item_id": view["id"],
                                                       "response": self.perfect(me["login_code"], view)}, sk)[1]

    def test_checkin_before_after(self):
        cls, tk = self.new_class(band=2)
        me, sk = self.new_student(cls, "Nova")
        ids = content.CHECKIN_IDS[("ai", 2)]
        self.assertEqual(self.call("POST", "/api/teacher/checkins", {"label": "Before"}, tk)[0], 201)

        # Every check-in question comes first, in order; no answers revealed, ratings untouched.
        start = self.call("GET", "/api/me", headers=sk)[1]["overall"]
        for i, want in enumerate(ids):
            view, res = self.answer_perfectly(me, sk)
            self.assertEqual(view["id"], want)
            self.assertEqual(view["checkin"], {"n": i + 1, "total": len(ids)})
            self.assertEqual(res, {"checkin": True, "remaining": len(ids) - i - 1})
        self.assertEqual(self.call("GET", "/api/me", headers=sk)[1]["overall"], start)

        # Then normal practice resumes, and it never serves the held-out check-in questions.
        for _ in range(12):
            view, res = self.answer_perfectly(me, sk)
            self.assertNotIn(view["id"], ids)
            self.assertNotIn("checkin", view)
        self.call("POST", "/api/teacher/checkins/close", {}, tk)

        self.call("POST", "/api/teacher/checkins", {"label": "After"}, tk)
        self.answer_perfectly(me, sk)  # answers 1 of 6, leaves one pending
        self.call("GET", "/api/next", headers=sk)
        self.call("POST", "/api/teacher/checkins/close", {}, tk)
        # Closing drops the half-done check-in question; practice resumes.
        self.assertNotIn("checkin", self.call("GET", "/api/next", headers=sk)[1])

        # Opening a new check-in while a question from the old one is pending drops that question.
        self.answer_perfectly(me, sk)  # finish the practice question already waiting
        self.call("POST", "/api/teacher/checkins", {"label": "Extra"}, tk)
        stale = self.call("GET", "/api/next", headers=sk)[1]
        self.assertIn("checkin", stale)
        self.call("POST", "/api/teacher/checkins", {"label": "Extra 2"}, tk)
        self.assertEqual(self.call("POST", "/api/answer", {"item_id": stale["id"], "response": 0}, sk)[0], 409)
        self.call("POST", "/api/teacher/checkins/close", {}, tk)

        cks = self.call("GET", "/api/teacher/class", headers=tk)[1]["checkins"]
        self.assertEqual([k["label"] for k in cks], ["Before", "After", "Extra", "Extra 2"])
        self.assertEqual(cks[0]["class_avg"], 1.0)
        self.assertEqual(cks[0]["completed"], 1)
        self.assertEqual(cks[1]["students"][str(me["id"])]["answered"], 1)
        self.assertEqual(cks[1]["completed"], 0)

    def test_focus_reports_export_growth_board(self):
        cls, tk = self.new_class(band=3)
        me, sk = self.new_student(cls, "Orbit")
        self.assertEqual(self.call("PATCH", "/api/teacher/class", {"focus": "nonsense"}, tk)[0], 400)
        self.call("PATCH", "/api/teacher/class", {"focus": "impact"}, tk)
        seen = []
        for _ in range(4):
            view, res = self.answer_perfectly(me, sk)
            seen.append(view)
            self.assertEqual(view["skill"], "impact")

        # Reports: only for challenges the student actually answered; one per student per question.
        self.assertEqual(self.call("POST", "/api/report", {"item_id": "p5a", "reason": "wrong"}, sk)[0], 404)
        self.assertEqual(self.call("POST", "/api/report", {"item_id": seen[0]["id"], "reason": "rude"}, sk)[0], 400)
        for reason in ("wrong", "confusing"):
            self.assertEqual(self.call("POST", "/api/report", {"item_id": seen[0]["id"], "reason": reason}, sk)[0], 200)
        reps = self.call("GET", "/api/teacher/class", headers=tk)[1]["reports"]
        self.assertEqual(reps, [{"item_id": seen[0]["id"], "prompt": content.ITEMS_BY_ID[seen[0]["id"]]["prompt"],
                                 "level": seen[0]["level"], "reasons": {"confusing": 1}}])

        st, raw = self.call("GET", "/api/me/export", headers=sk, raw=True)
        rec = json.loads(raw)
        self.assertEqual((st, rec["nickname"], len(rec["attempts_log"])), (200, "Orbit", 4))

        # Growth board ranks by improvement and hides raw ratings and students who haven't played.
        self.new_student(cls, "Idle")
        self.call("PATCH", "/api/teacher/class", {"leaderboard": True}, tk)
        board = self.call("GET", "/api/leaderboard", headers=sk)[1]
        self.assertEqual([r["nickname"] for r in board], ["Orbit"])
        self.assertNotIn("overall", board[0])

    def test_calibrate_script(self):
        import calibrate
        cls, tk = self.new_class(band=0)
        me, sk = self.new_student(cls, "Pip")
        for _ in range(10):
            self.answer_perfectly(me, sk)
        with self.store.lock:
            results = calibrate.measure(self.store.db, min_n=1)
        self.assertTrue(results)
        for r in results:
            self.assertEqual(r["avg_score"], 1.0)
            self.assertGreater(r["guess"], r["measured"])  # everyone got it right, so it's easier than guessed

    def test_migrates_old_database(self):
        """A database from the first release (no focus / rating_before columns) upgrades in place."""
        import tempfile
        path = os.path.join(tempfile.mkdtemp(), "old.db")
        old = sqlite3.connect(path)
        old.executescript("""
            CREATE TABLE classes (id INTEGER PRIMARY KEY, name TEXT NOT NULL, band INTEGER NOT NULL,
              join_code TEXT UNIQUE NOT NULL, teacher_key_hash TEXT UNIQUE NOT NULL,
              leaderboard INTEGER NOT NULL, created REAL NOT NULL);
            CREATE TABLE attempts (id INTEGER PRIMARY KEY, student_id INTEGER NOT NULL, item_id TEXT NOT NULL,
              skill TEXT NOT NULL, level INTEGER NOT NULL, score REAL NOT NULL, delta REAL NOT NULL, ts REAL NOT NULL);
            INSERT INTO classes VALUES (1, 'Old class', 2, 'ABCDEF', 'x', 1, 0);""")
        old.commit()
        old.close()
        st = server.Store(path)
        self.assertIn("focus", {r["name"] for r in st.db.execute("PRAGMA table_info(classes)")})
        self.assertIn("rating_before", {r["name"] for r in st.db.execute("PRAGMA table_info(attempts)")})
        self.assertEqual(st.db.execute("SELECT name FROM classes").fetchone()[0], "Old class")
        # Classes from before courses existed are AI Literacy classes.
        self.assertEqual(st.db.execute("SELECT course FROM classes").fetchone()[0], "ai")

    def test_keepalive_unread_body_does_not_corrupt_next_request(self):
        """Browsers reuse connections. A body the route never reads (or that an auth
        error skipped) must not be parsed as the start of the next request."""
        import http.client
        cls, tk = self.new_class()
        conn = http.client.HTTPConnection("127.0.0.1", self.srv.server_address[1])
        hdrs = {"Content-Type": "application/json", **tk}
        for method, path, body, want in [
            ("POST", "/api/teacher/checkins/close", "{}", 200),                     # route ignores the body
            ("POST", "/api/teacher/checkins", '{"label": "x"}', 201),
            ("GET", "/api/teacher/class", None, 200),
        ]:
            conn.request(method, path, body=body, headers=hdrs)
            r = conn.getresponse()
            r.read()
            self.assertEqual(r.status, want, path)
        conn.request("POST", "/api/teacher/checkins", body='{"label": "y"}',
                     headers={"Content-Type": "application/json", "X-Teacher-Key": "wrong"})
        r = conn.getresponse(); r.read()
        self.assertEqual(r.status, 401)
        conn.request("GET", "/api/teacher/class", headers=tk)
        r = conn.getresponse(); r.read()
        self.assertEqual(r.status, 200)
        conn.close()

    def test_stars_and_streaks(self):
        st, cls = self.call("POST", "/api/classes", {"name": "Stars", "band": 1})
        me, sk = self.new_student(cls, "Star")
        self.assertEqual((me["stars"], me["streak"], me["best_streak"]), (0, 0, 0))
        for i in range(3):
            _, res = self.answer_perfectly(me, sk)
            self.assertEqual(res["streak"], i + 1)
        self.assertEqual(res["stars"], 9)
        view = self.call("GET", "/api/next", headers=sk)[1]
        item = content.ITEMS_BY_ID[view["id"]]
        resp = self.perfect(me["login_code"], view)
        if item["type"] == "mc":
            wrong = (resp + 1) % len(view["choices"])
        elif item["type"] == "number":
            wrong = resp + 1000
        else:
            wrong = list(reversed(resp))
        res = self.call("POST", "/api/answer", {"item_id": view["id"], "response": wrong}, sk)[1]
        if not res["correct"]:
            self.assertEqual(res["streak"], 0)
            self.assertEqual(res["best_streak"], 3)
        me2 = self.call("GET", "/api/me", headers=sk)[1]
        self.assertGreaterEqual(me2["stars"], 9)
        self.assertEqual(me2["best_streak"], 3 if not res["correct"] else 4)
        self.assertEqual(me2["streak"], 0 if not res["correct"] else 4)

    def test_money_course_class(self):
        st, cls = self.call("POST", "/api/classes", {"name": "Business 101", "band": 3, "course": "money"})
        self.assertEqual(st, 201)
        tk = {"X-Teacher-Key": cls["teacher_key"]}
        me, sk = self.new_student(cls, "Founder")
        self.assertEqual(me["course"], "money")
        self.assertEqual(set(me["skills"]), set(content.skill_ids("money")))

        skills = set()
        for _ in range(12):
            view, res = self.answer_perfectly(me, sk)
            self.assertEqual(content.ITEMS_BY_ID[view["id"]]["course"], "money")
            self.assertTrue(res["correct"])
            skills.add(res["skill"])
        self.assertEqual(skills, set(content.skill_ids("money")))

        # Focus must be one of this course's skills.
        self.assertEqual(self.call("PATCH", "/api/teacher/class", {"focus": "learning"}, tk)[0], 400)
        self.assertEqual(self.call("PATCH", "/api/teacher/class", {"focus": "business"}, tk)[0], 200)
        view = self.call("GET", "/api/next", headers=sk)[1]
        self.assertEqual(view["skill"], "business")

        # Check-ins use this course's questions.
        self.call("POST", "/api/answer", {"item_id": view["id"], "response": self.perfect(me["login_code"], view)}, sk)
        self.call("POST", "/api/teacher/checkins", {"label": "Before"}, tk)
        self.assertEqual(self.call("GET", "/api/next", headers=sk)[1]["id"], content.CHECKIN_IDS[("money", 3)][0])

        dash = self.call("GET", "/api/teacher/class", headers=tk)[1]
        self.assertEqual(dash["course"], "money")
        csv_txt = self.call("GET", "/api/teacher/export.csv", headers=tk, raw=True)[1]
        self.assertIn("Starting a Business", csv_txt.splitlines()[0])
        self.assertIn("Builder", csv_txt)  # money-course level name for grades 9-12

        self.assertEqual(self.call("POST", "/api/classes", {"name": "x", "band": 1, "course": "cooking"})[0], 400)
        st, solo = self.call("POST", "/api/join", {"nickname": "Solo", "band": 4, "course": "money"})
        self.assertEqual((st, solo["course"]), (201, "money"))

    def test_solo_and_validation(self):
        self.assertEqual(self.call("POST", "/api/join", {"nickname": "Ada", "band": 5})[0], 201)
        self.assertEqual(self.call("POST", "/api/join", {"nickname": "<script>", "band": 0})[0], 400)
        self.assertEqual(self.call("POST", "/api/join", {"nickname": "Ada", "band": 9})[0], 400)
        self.assertEqual(self.call("POST", "/api/join", {"nickname": "Ada", "join_code": "ZZZZZZ"})[0], 404)
        self.assertEqual(self.call("GET", "/api/me", headers={"X-Student-Code": "nope"})[0], 401)
        self.assertEqual(self.call("GET", "/api/teacher/class", headers={"X-Teacher-Key": "nope"})[0], 401)

    def test_static_and_traversal(self):
        with urllib.request.urlopen(self.base + "/") as r:
            self.assertIn(b"AI Ladder", r.read())
            self.assertIn("default-src 'self'", r.headers["Content-Security-Policy"])
        self.assertEqual(self.call("GET", "/../server.py")[0], 404)
        self.assertEqual(self.call("GET", "/%2e%2e/server.py")[0], 404)


if __name__ == "__main__":
    unittest.main(verbosity=1)
