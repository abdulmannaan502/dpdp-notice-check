"""Heuristic DPDP Rule 3 notice checker. Stdlib only."""
import json, re, pathlib

def load_rules():
    return json.loads((pathlib.Path(__file__).parent / "rules.json").read_text(encoding="utf-8"))

def _count(patterns, text):
    return sum(1 for p in patterns if re.search(p, text, re.I))

def _evidence(patterns, text, n=2):
    out = []
    for p in patterns:
        for m in re.finditer(p, text, re.I):
            s = max(0, m.start() - 50); e = min(len(text), m.end() + 50)
            out.append(" ".join(text[s:e].split()))
            if len(out) >= n: return out
    return out

def analyze(text, rules=None):
    rules = rules or load_rules()
    results, got, total = [], 0, 0
    for c in rules["checks"]:
        t = c["type"]; w = c["weight"]; total += w
        if t == "min_distinct_terms":
            terms = rules[c["terms"]]
            found = [x for x in terms if re.search(r"\b" + re.escape(x) + r"\b", text, re.I)]
            ok = len(found) >= c["min"]; ev = found[:10]
        elif t == "absent_patterns":
            hits = _evidence(c["patterns"], text, 3)
            ok = not hits; ev = hits
        elif t == "min_patterns":
            ok = _count(c["patterns"], text) >= c["min"]; ev = _evidence(c["patterns"], text, 2)
        else:  # all_patterns: at least one present
            ok = _count(c["patterns"], text) >= 1; ev = _evidence(c["patterns"], text, 1)
        if ok: got += w
        results.append({"id": c["id"], "title": c["title"], "passed": ok, "weight": w,
                        "evidence": ev, "hint": None if ok else c["fail_hint"]})
    score = round(100 * got / total)
    band = "Ready" if score >= 80 else "Partial" if score >= 50 else "High policy debt"
    return {"score": score, "band": band, "words": len(text.split()), "results": results}

def to_markdown(r):
    lines = [f"# DPDP notice check: {r['score']}/100 ({r['band']})", "",
             "Heuristic screen against Rule 3 themes. Not legal advice.", ""]
    for x in r["results"]:
        lines.append(f"- [{'x' if x['passed'] else ' '}] **{x['title']}**" + ("" if x["passed"] else f": {x['hint']}"))
    return "\n".join(lines)
