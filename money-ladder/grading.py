"""Serve challenges to students and grade their responses.

serve(item, rng) returns (public_view, state). public_view goes to the browser
and never contains the answer; state (the shuffle order) stays on the server
until the student submits, then grade(item, state, response) scores it.

Scores are in [0, 1] so partial credit feeds the rating update smoothly.
"""
import math


class BadResponse(ValueError):
    pass


def _perm(rng, n):
    p = list(range(n))
    rng.shuffle(p)
    return p


def serve(item, rng):
    kind = item["type"]
    base = {"id": item["id"], "type": kind, "prompt": item["prompt"],
            "level": item["level"], "skill": item["skill"]}
    if kind == "mc":
        p = _perm(rng, len(item["choices"]))
        return {**base, "choices": [item["choices"][i] for i in p]}, {"perm": p}
    if kind == "sort":
        p = _perm(rng, len(item["cards"]))
        return {**base, "bins": item["bins"], "cards": [item["cards"][i]["text"] for i in p]}, {"perm": p}
    if kind == "order":
        p = _perm(rng, len(item["steps"]))
        if p == sorted(p):  # never serve it already solved
            p.reverse()
        return {**base, "steps": [item["steps"][i] for i in p]}, {"perm": p}
    if kind == "plan":
        perms = [_perm(rng, len(s["options"])) for s in item["slots"]]
        slots = [{"label": s["label"], "options": [s["options"][i]["text"] for i in p]}
                 for s, p in zip(item["slots"], perms)]
        return {**base, "slots": slots, "preview": item["preview"]}, {"perms": perms}
    if kind == "number":
        return {**base, "unit": item["unit"], "prefix": item["prefix"]}, {}
    raise ValueError(f"unknown challenge type {kind}")


def _int_list(resp, n, hi):
    if not isinstance(resp, list) or len(resp) != n:
        raise BadResponse(f"expected a list of {n} numbers")
    out = []
    for v in resp:
        if not isinstance(v, int) or isinstance(v, bool) or not 0 <= v < hi:
            raise BadResponse("answer out of range")
        out.append(v)
    return out


def grade(item, state, response):
    """Returns (score in [0,1], feedback dict for the browser)."""
    kind = item["type"]

    if kind == "mc":
        p = state["perm"]
        if not isinstance(response, int) or isinstance(response, bool) or not 0 <= response < len(p):
            raise BadResponse("choose one option")
        correct_shown = p.index(item["answer"])
        ok = response == correct_shown
        return (1.0 if ok else 0.0), {"correct_choice": correct_shown}

    if kind == "sort":
        p = state["perm"]
        resp = _int_list(response, len(p), len(item["bins"]))
        truth = [item["cards"][i]["bin"] for i in p]
        right = [r == t for r, t in zip(resp, truth)]
        return sum(right) / len(right), {"truth": truth, "right": right}

    if kind == "order":
        p = state["perm"]
        n = len(p)
        # response: the shown-step indices in the order the student put them.
        resp = _int_list(response, n, n)
        if sorted(resp) != list(range(n)):
            raise BadResponse("use every step exactly once")
        ranks = [p[i] for i in resp]  # true position of each step as placed
        pairs = n * (n - 1) // 2
        good = sum(1 for a in range(n) for b in range(a + 1, n) if ranks[a] < ranks[b])
        return good / pairs, {"correct_order": [p.index(i) for i in range(n)]}

    if kind == "plan":
        perms = state["perms"]
        resp = _int_list(response, len(perms), 99)
        pts, best, tips = 0, 0, []
        for slot, p, r in zip(item["slots"], perms, resp):
            if r >= len(p):
                raise BadResponse("answer out of range")
            chosen = slot["options"][p[r]]
            top = max(slot["options"], key=lambda o: o["pts"])
            pts += chosen["pts"]
            best += top["pts"]
            tips.append({"label": slot["label"], "chosen": chosen["text"], "pts": chosen["pts"],
                         "best": top["text"]})
        return pts / best, {"slots": tips}

    if kind == "number":
        if not isinstance(response, (int, float)) or isinstance(response, bool) or not math.isfinite(response):
            raise BadResponse("type a number")
        ok = abs(response - item["answer"]) <= item["tolerance"] + 1e-9
        return (1.0 if ok else 0.0), {"answer": item["answer"]}

    raise ValueError(f"unknown challenge type {kind}")
