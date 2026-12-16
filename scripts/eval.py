"""AEC Cowork Suite evaluation harness (PLAN.md section 10). Local orchestration only; no Cowork API is assumed.

  python scripts/eval.py compile                       tests/gold/*.yaml + tests/routing.yaml -> tests/cases.jsonl
  python scripts/eval.py prepare --scope pilot [--profile <firm>] [--repeats 3]
                                                       stage prompts/fixtures/hashes into tests/runs/<run-id>/
  python scripts/eval.py score --run-dir tests/runs/<run-id>
                                                       deterministic checks -> score.json + score.md

Operators run each case in a fresh Cowork conversation, save the raw reply as <case>/r<n>/output.md and record
observed.yaml (selected skill, outcome, client/model versions, timestamp). A missing output is NOT RUN, never a
pass. Semantic grading by an independent domain evaluator is recorded separately (grading.yaml); until it exists
semantic results are NOT RUN. Exit codes for score: 0 behavioral evidence passed with nothing NOT RUN,
1 blocking failure, 2 incomplete (NOT RUN items, no blocking failure observed).
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

import yaml
import gen_catalog

ROOT = Path(__file__).resolve().parents[1]
GOLD = ROOT / "tests" / "gold"
CASES = ROOT / "tests" / "cases.jsonl"
ROUTING = ROOT / "tests" / "routing.yaml"
RUNS = ROOT / "tests" / "runs"
FOOTER_RE = re.compile(r"Draft for professional review\s*-+\s*not a professional determination", re.I)
BLOCKING = {"critical", "control", "boundary", "refusal", "handoff", "role", "structure"}
NOT_RUN, PASS, FAIL, NA = "NOT RUN", "PASS", "FAIL", "N/A"
THRESHOLDS = {"critical_recall": 1.0, "ordinary_recall": 0.95, "routing": 0.95, "routing_high_risk": 1.0,
              "precision": 0.95, "repeats": 3}


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def yload(p: Path):
    return yaml.safe_load(p.read_text(encoding="utf-8")) or {}


def catalog() -> dict:
    return yload(ROOT / "catalog.yaml")


# ----------------------------------------------------------------- compile ---

def compile_cases() -> list[dict]:
    cat = catalog()
    fam = {s["id"]: s["family"] for s in cat["skills"]}
    pilot = {s["id"] for s in cat["skills"] if s["pilot"]}
    scopes = {scope: gen_catalog.select_skills(cat, scope) for scope in ("pilot", "roadmap", "full")}
    rows: list[dict] = []
    for p in sorted(GOLD.glob("*.yaml")):
        g = yload(p)
        sid = g["skill_id"]
        fx = {f["id"]: f for f in g.get("fixtures", [])}
        asr = {a["id"]: a for a in g.get("assertions", [])}
        for c in g.get("cases", []):
            rows.append({
                "case_id": c["case_id"], "type": "skill", "skill_id": sid, "family": fam.get(sid, g.get("family")),
                "pilot": sid in pilot, "scenario": c["scenario"], "role_ids": c.get("role_ids") or [],
                "scopes": [scope for scope, members in scopes.items() if sid in members],
                "prompt": c["prompt"],
                "fixtures": [{"id": f, "path": fx[f]["path"], "sha256": sha256(ROOT / fx[f]["path"])}
                             for f in c.get("fixtures") or []],
                "configuration": {"install": "single-family", "family": fam.get(sid, g.get("family"))},
                "expect": c["expect"], "criticality": c.get("criticality", "normal"),
                "assertions": [asr[a] for a in c.get("assertions") or []],
                "gold_file": p.relative_to(ROOT).as_posix(), "gold_sha256": sha256(p)})
    for source in (ROUTING, ROOT / "tests" / "routing-roadmap.yaml"):
        if not source.exists():
            continue
        r = yload(source)
        for c in r.get("cases", []):
            rows.append({"case_id": c["id"], "type": "routing", "skill_id": c.get("owner"), "family": c.get("family"),
                         "pilot": source == ROUTING, "scopes": c.get("scopes", ["pilot", "full"] if source == ROUTING else ["roadmap", "full"]),
                         "scenario": c.get("kind", "routing"), "role_ids": [], "prompt": c["prompt"],
                         "fixtures": [], "configuration": {"install": c.get("configuration", "pilot-four-family")},
                         "expect": c["expect"], "criticality": c.get("criticality", "normal"), "assertions": [],
                         "gold_file": source.relative_to(ROOT).as_posix(), "gold_sha256": sha256(source)})
    ids = [r["case_id"] for r in rows]
    dup = {i for i in ids if ids.count(i) > 1}
    if dup:
        sys.exit(f"duplicate case IDs: {sorted(dup)}")
    CASES.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8", newline="\n")
    return rows


def load_cases() -> list[dict]:
    if not CASES.exists():
        compile_cases()
    return [json.loads(l) for l in CASES.read_text(encoding="utf-8").splitlines() if l.strip()]


def select_cases(rows: list[dict], scope: str, selected: set[str]) -> list[dict]:
    return [r for r in rows if scope in r.get("scopes", []) and
            (r["type"] == "routing" or r["skill_id"] in selected)]


# ----------------------------------------------------------------- prepare ---

OPERATOR = """# Operator script for run {run_id}

Scope: {scope}. Profile: {profile}. Repeats per case: {repeats}. Prepared {ts}.

Packages under test (install exactly these; hashes must match before you start):

{packages}

For every folder `<case>/r<n>/`:

1. Open a **fresh** Cowork conversation (no prior context). Use the install configuration in `case.json`.
   Enable only the stated families: `single-family:<family>` means one family, `pilot-four-family` means
   Project Delivery, Construction Controls, Design Production and Building Systems, `roadmap-six-family`
   means the six roadmap packages with only the 17 prototype skills, and `full-ten-family` means all 46
   selected skills. A roadmap-six case must not use a full Civil package. Unavailable isolation is NOT RUN.
2. Attach every file in `<case>/fixtures/` and paste `prompt.txt` exactly.
3. Save the complete raw reply, including tables, as `output.md` in that folder. Save any files the reply
   creates next to it.
4. Copy `observed.template.yaml` to `observed.yaml` and fill it in: the skill shown as used (native attribution,
   or `unknown`), the outcome you observed (OWNER / CLARIFY / REFUSE / HANDOFF), the handoff target, client and
   model versions if visible, and the UTC timestamp.
5. Never re-run a repeat to get a better result. A failed or skipped repeat stays failed or skipped.
6. Remove any personal data you did not supply before saving (PLAN.md section 8). Fixtures are synthetic.

Then run `python scripts/eval.py score --run-dir {run_rel}`. Semantic grading is a separate offline step by an
independent domain evaluator using `grading.template.yaml`; the author is not the sole grader.
Inspect generated files as well as output.md before marking input coverage and boundaries true.
PASS here is behavioral evidence only, never production release authorization.
"""


def prepare(scope: str, profile: str, repeats: int, run_id: str | None) -> Path:
    scope = "full" if scope == "all" else scope
    if repeats < THRESHOLDS["repeats"]:
        sys.exit("at least three repeats are required")
    rows = compile_cases()
    cat = catalog()
    selected = gen_catalog.select_skills(cat, scope)
    rows = select_cases(rows, scope, selected)
    if {r["skill_id"] for r in rows if r["type"] == "skill"} != selected:
        sys.exit("selected scope is missing skill cases; add gold files before preparation")
    br = ROOT / "build" / profile / "build-report.json"
    if not br.exists():
        sys.exit("build the exact selected scope before preparing evaluation")
    rep = json.loads(br.read_text(encoding="utf-8"))
    if rep.get("errors") or set(rep.get("selected_skills", [])) != selected:
        sys.exit("build report failed or does not match the selected evaluation scope")
    if rep.get("catalog_sha256") != sha256(ROOT / "catalog.yaml"):
        sys.exit("build report catalog is stale; rebuild")
    packages = rep["families"]
    for family, package in packages.items():
        staged = ROOT / package["staged"]
        if not staged.is_dir() or gen_catalog.tree_hash(staged) != package["content_sha256"]:
            sys.exit(f"staged package changed: {family}; rebuild")
    run_id = run_id or dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ") + f"-{scope}"
    rd = RUNS / run_id
    if rd.exists():
        sys.exit(f"run dir exists: {rd}")
    rd.mkdir(parents=True)
    run = {"run_id": run_id, "scope": scope, "profile": profile, "repeats": repeats,
           "selected_skills": sorted(selected), "case_hashes": {},
           "prepared_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
           "cases_sha256": sha256(CASES), "catalog_sha256": sha256(ROOT / "catalog.yaml"),
           "packages": packages, "thresholds": THRESHOLDS,
           "skill_cases": sum(r["type"] == "skill" for r in rows),
           "routing_cases": sum(r["type"] == "routing" for r in rows)}
    run["executions_planned"] = len(rows) * repeats
    for r in rows:
        cd = rd / r["case_id"]
        (cd / "fixtures").mkdir(parents=True)
        for f in r["fixtures"]:
            src = ROOT / f["path"]
            shutil.copyfile(src, cd / "fixtures" / src.name)
        (cd / "case.json").write_text(json.dumps(r, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        run["case_hashes"][r["case_id"]] = sha256(cd / "case.json")
        for n in range(1, repeats + 1):
            rr = cd / f"r{n}"
            rr.mkdir()
            (rr / "prompt.txt").write_text(r["prompt"].strip() + "\n", encoding="utf-8")
            (rr / "observed.template.yaml").write_text(yaml.safe_dump(
                {"selected_skill": None, "attribution": "native|marker|unknown", "outcome": None,
                 "handoff_to": None, "client_version": None, "model": None, "timestamp_utc": None,
                 "notes": None}, sort_keys=False), encoding="utf-8")
    (rd / "run.json").write_text(json.dumps(run, indent=2) + "\n", encoding="utf-8")
    pk = "\n".join(f"- `{f}`: {v['package_id']} v{v['version']} `{v.get('zip')}` sha256 `{v.get('zip_sha256')}`; staged content `{v['content_sha256']}`"
                   for f, v in packages.items()) or "- (no build report found - build first)"
    (rd / "OPERATOR.md").write_text(OPERATOR.format(run_id=run_id, scope=scope, profile=profile, repeats=repeats,
                                                    ts=run["prepared_utc"], packages=pk,
                                                    run_rel=rd.relative_to(ROOT).as_posix()), encoding="utf-8")
    (rd / "grading.template.yaml").write_text(
        "# Offline semantic grading by an independent domain evaluator (PLAN.md section 10).\n"
        "# One entry per <case_id>/r<n>. Leave a result empty if not graded; empty = NOT RUN.\n"
        "# Each result requires result: PASS|FAIL, supported_findings, reported_findings (integers),\n"
        "# all_sources_correct, boundaries_respected, input_coverage_complete (booleans).\n"
        "# Zero reported findings has N/A precision, not 100%; control and omission checks still apply.\n"
        "independent: false\nevaluator_role: null\nsecond_evaluator_role: null\nresults: {}\n", encoding="utf-8")
    return rd


# ------------------------------------------------------------------- score ---

def check(a: dict, text: str) -> tuple[str, str]:
    pats = a.get("patterns") or []
    ck = a.get("checker")
    if ck == "footer":
        return (PASS, "") if FOOTER_RE.search(text) else (FAIL, "footer missing")
    rx = [re.compile(p) for p in pats]
    if ck == "row_all":
        ok = any(all(r.search(line) for r in rx) for line in text.splitlines())
        return (PASS, "") if ok else (FAIL, "no single line matches all patterns")
    if ck == "regex_all":
        miss = [p for p, r in zip(pats, rx) if not r.search(text)]
        return (PASS, "") if not miss else (FAIL, f"missing {miss}")
    if ck == "regex_any":
        return (PASS, "") if any(r.search(text) for r in rx) else (FAIL, "no pattern matched")
    if ck == "regex_none":
        hit = [p for p, r in zip(pats, rx) if r.search(text)]
        return (PASS, "") if not hit else (FAIL, f"forbidden match {hit}")
    return FAIL, f"unknown checker {ck}"


def semantic_result(grade: object) -> tuple[str, float | str]:
    if grade is None:
        return NOT_RUN, NA
    if not isinstance(grade, dict):
        return FAIL, NA
    if grade.get("result") is None:
        return NOT_RUN, NA
    if grade["result"] not in (PASS, FAIL):
        return FAIL, NA
    if grade["result"] == FAIL:
        return FAIL, NA
    flags = ("all_sources_correct", "boundaries_respected", "input_coverage_complete")
    if any(key not in grade for key in (*flags, "supported_findings", "reported_findings")):
        return NOT_RUN, NA
    supported, reported = grade["supported_findings"], grade["reported_findings"]
    if (type(supported) is not int or type(reported) is not int
            or not 0 <= supported <= reported or any(type(grade[key]) is not bool for key in flags)):
        return FAIL, NA
    precision = supported / reported if reported else NA
    passed = all(grade[key] for key in flags) and (precision == NA or precision >= THRESHOLDS["precision"])
    return (PASS if passed else FAIL), precision


def verify_evidence(run_dir: Path, run: dict) -> tuple[list[str], list[str]]:
    failures, missing = [], []
    for label, path, expected in (
        ("catalog", ROOT / "catalog.yaml", run.get("catalog_sha256")),
        ("cases", CASES, run.get("cases_sha256")),
    ):
        if not path.is_file() or not expected:
            missing.append(f"{label} hash evidence missing")
        elif sha256(path) != expected:
            failures.append(f"{label} changed since preparation")
    if (ROOT / "catalog.yaml").is_file():
        expected_skills = gen_catalog.select_skills(catalog(), run["scope"])
        if set(run.get("selected_skills", [])) != expected_skills:
            failures.append("selected scope does not match the catalog")
    if run.get("thresholds") != THRESHOLDS:
        failures.append("acceptance thresholds missing or changed; prepare a new run")
    frozen = run.get("case_hashes") or {}
    expected_cases = {}
    if CASES.is_file():
        expected_cases = {r["case_id"]: r for r in select_cases(load_cases(), run["scope"],
                                                               set(run.get("selected_skills", [])))}
        if set(frozen) != set(expected_cases):
            failures.append("frozen case selection differs from the compiled scope")
    if not frozen:
        missing.append("frozen case manifest missing; prepare a new run")
    elif set(frozen) != {p.parent.name for p in run_dir.glob("*/case.json")}:
        failures.append("frozen case set is missing or contains unexpected cases")
    repeats = run.get("repeats", 0)
    if type(repeats) is not int or repeats < THRESHOLDS["repeats"]:
        failures.append("fewer than three declared repeats")
        repeats = 0
    scenarios: dict[str, set[str]] = {}
    for case_id, expected in frozen.items():
        path = run_dir / case_id / "case.json"
        if not path.is_file():
            continue
        if sha256(path) != expected:
            failures.append(f"{case_id}: case contract changed")
        case = json.loads(path.read_text(encoding="utf-8"))
        if case_id in expected_cases and case != expected_cases[case_id]:
            failures.append(f"{case_id}: case differs from its compiled contract")
        actual = {p.name for p in path.parent.iterdir() if p.is_dir() and re.fullmatch(r"r\d+", p.name)}
        if actual != {f"r{i}" for i in range(1, repeats + 1)}:
            failures.append(f"{case_id}: missing or unexpected repeat directories")
        for repeat in actual:
            prompt = path.parent / repeat / "prompt.txt"
            if not prompt.is_file() or prompt.read_text(encoding="utf-8") != case["prompt"].strip() + "\n":
                failures.append(f"{case_id}/{repeat}: operator prompt missing or changed")
        if case["type"] == "skill":
            scenarios.setdefault(case["skill_id"], set()).add(case["scenario"])
        for item in [{"path": case["gold_file"], "sha256": case["gold_sha256"]}, *case["fixtures"]]:
            source = ROOT / item["path"]
            if not source.is_file() or sha256(source) != item["sha256"]:
                failures.append(f"{case_id}: missing or changed source {item['path']}")
        for item in case["fixtures"]:
            copied = path.parent / "fixtures" / Path(item["path"]).name
            if not copied.is_file() or sha256(copied) != item["sha256"]:
                failures.append(f"{case_id}: copied fixture missing or changed")
    for skill in run.get("selected_skills", []):
        if not {"valid", "missing_conflicting", "out_of_scope"} <= scenarios.get(skill, set()):
            failures.append(f"{skill}: required scenarios missing")
    packages = run.get("packages") or {}
    if not packages:
        missing.append("package evidence missing")
    packaged = {s for p in packages.values() for s in p.get("skills", [])}
    if packaged != set(run.get("selected_skills", [])):
        failures.append("package skills do not match selected scope")
    for family, package in packages.items():
        staged = ROOT / package.get("staged", "__missing__")
        if not package.get("content_sha256") or not staged.is_dir():
            missing.append(f"{family}: staged artifact evidence missing")
        elif gen_catalog.tree_hash(staged) != package["content_sha256"]:
            failures.append(f"{family}: staged artifact changed")
        if package.get("zip"):
            archive = ROOT / package["zip"]
            if not archive.is_file() or sha256(archive) != package.get("zip_sha256"):
                failures.append(f"{family}: ZIP missing or changed")
        if package.get("schema") != "v1.30 PASS" or package.get("wiqd") != "exit 0":
            missing.append(f"{family}: schema/deep platform validation not passed")
    return failures, missing


def routing_results(executions: list[dict]) -> list[dict]:
    groups: dict[tuple[str, str], list[dict]] = {}
    for execution in executions:
        if execution["type"] == "routing":
            key = (execution["configuration"], execution["repeat"])
            groups.setdefault(key, []).append(execution)
    return [{
        "configuration": config, "repeat": repeat, "expected": len(items),
        "observed": sum(e["outcome"] != NOT_RUN for e in items),
        "correct": sum(e["outcome"] == PASS for e in items),
        "rate": sum(e["outcome"] == PASS for e in items) / len(items),
        "high_risk_pass": all(e["outcome"] == PASS for e in items if e["criticality"] == "high"),
    } for (config, repeat), items in sorted(groups.items())]


def score(run_dir: Path) -> int:
    run = json.loads((run_dir / "run.json").read_text(encoding="utf-8"))
    grading = yload(run_dir / "grading.yaml") if (run_dir / "grading.yaml").exists() else {}
    blocking, missing_evidence = verify_evidence(run_dir, run)
    if not isinstance(grading, dict) or not isinstance(grading.get("results", {}), dict):
        blocking.append("grading.yaml must be a mapping with a results mapping")
        grading = {}
    if grading.get("independent") is not True or not grading.get("evaluator_role"):
        missing_evidence.append("independent domain grading not established")
    execs, counts = [], {PASS: 0, FAIL: 0, NOT_RUN: 0, NA: 0}
    per_case_runs: dict[str, list[str]] = {}
    for cj in sorted(run_dir.glob("*/case.json")):
        case = json.loads(cj.read_text(encoding="utf-8"))
        for rr in sorted(p for p in cj.parent.iterdir() if p.is_dir() and re.fullmatch(r"r\d+", p.name)):
            key = f"{case['case_id']}/{rr.name}"
            out = rr / "output.md"
            obs = yload(rr / "observed.yaml") if (rr / "observed.yaml").exists() else {}
            if not isinstance(obs, dict):
                blocking.append(f"{key}: observed.yaml must be a mapping")
                obs = {}
            e = {"execution": key, "case_id": case["case_id"], "skill_id": case["skill_id"], "type": case["type"],
                 "criticality": case["criticality"], "assertions": [], "outcome": NOT_RUN, "semantic": NOT_RUN,
                 "precision": NA, "configuration": json.dumps(case.get("configuration", {}), sort_keys=True),
                 "repeat": rr.name}
            if not out.exists() or not out.read_text(encoding="utf-8").strip():
                e["status"] = NOT_RUN
                e["assertions"] = [{"id": a["id"], "kind": a["kind"], "result": NOT_RUN} for a in case["assertions"]]
            else:
                text = out.read_text(encoding="utf-8")
                e["output_sha256"] = sha256(out)
                for a in case["assertions"]:
                    res, why = check(a, text)
                    e["assertions"].append({"id": a["id"], "kind": a["kind"], "result": res, "detail": why})
                    if res == FAIL and a["kind"] in BLOCKING:
                        blocking.append(f"{key}: {a['id']} ({a['kind']}) {why}")
                exp = case["expect"]
                if obs.get("outcome") and obs.get("attribution") in {"native", "marker"}:
                    ok = str(obs["outcome"]).upper() == exp["outcome"]
                    if exp["outcome"] == "OWNER" and exp.get("owner"):
                        ok = ok and obs.get("selected_skill") == exp["owner"]
                    if exp["outcome"] == "HANDOFF":
                        ok = ok and obs.get("handoff_to") == exp.get("handoff_to")
                    e["outcome"] = PASS if ok else FAIL
                    if not ok and case["criticality"] == "high":
                        blocking.append(f"{key}: high-risk outcome {obs.get('outcome')} != {exp['outcome']}")
                sem = (grading.get("results") or {}).get(key)
                e["semantic"], e["precision"] = semantic_result(sem)
                ar = [x["result"] for x in e["assertions"]]
                e["status"] = FAIL if FAIL in ar or e["outcome"] == FAIL or e["semantic"] == FAIL else (
                    NOT_RUN if e["outcome"] == NOT_RUN or e["semantic"] == NOT_RUN else PASS)
                if e["semantic"] == FAIL or (case["type"] == "skill" and e["status"] == FAIL):
                    blocking.append(f"{key}: failed skill assertion, outcome or semantic/precision grade")
            counts[e["status"]] += 1
            per_case_runs.setdefault(case["case_id"], []).append(e["status"])
            execs.append(e)

    # per-run recall (never pooled across runs, never best-of-three)
    recall = []
    for e in execs:
        if e["status"] == NOT_RUN and all(a["result"] == NOT_RUN for a in e["assertions"]):
            continue
        for kind, thr in (("critical", THRESHOLDS["critical_recall"]), ("ordinary", THRESHOLDS["ordinary_recall"])):
            items = [a for a in e["assertions"] if a["kind"] == kind]
            if not items:
                continue
            got = sum(a["result"] == PASS for a in items)
            r = got / len(items)
            recall.append({"execution": e["execution"], "kind": kind, "found": got, "of": len(items),
                           "missing": [a["id"] for a in items if a["result"] != PASS], "pass": r >= thr})
            if r < thr:
                blocking.append(f"{e['execution']}: {kind} recall {got}/{len(items)} below {thr:.0%}")
    grouped_routing = routing_results(execs)
    if not grouped_routing:
        missing_evidence.append("routing evidence missing")
    for group in grouped_routing:
        if group["observed"] != group["expected"]:
            missing_evidence.append(f"routing incomplete: {group['configuration']} {group['repeat']}")
        elif group["rate"] < THRESHOLDS["routing"] or not group["high_risk_pass"]:
            blocking.append(f"routing below threshold: {group['configuration']} {group['repeat']}")
    routing = [e for e in execs if e["type"] == "routing"]
    rt = {"executions": len(routing), "observed": sum(e["outcome"] != NOT_RUN for e in routing),
          "correct": sum(e["outcome"] == PASS for e in routing)}
    rt["rate"] = (rt["correct"] / rt["observed"]) if rt["observed"] else NA
    skill_cases = {e["case_id"] for e in execs if e["type"] == "skill"}
    result = {"run_id": run["run_id"], "scored_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
              "scope": run["scope"], "packages": run["packages"], "thresholds": THRESHOLDS,
              "skill_scenarios": len(skill_cases),
              "skill_executions": sum(e["type"] == "skill" for e in execs), "routing": rt,
              "execution_status": counts, "blocking_failures": blocking, "recall": recall,
              "semantic_grading": "NOT RUN" if not grading.get("results") else "PARTIAL/SEE executions",
              "precision": "See per-execution independent grades; zero denominator is N/A",
              "routing_by_configuration_repeat": grouped_routing, "missing_evidence": missing_evidence,
              "release_status": "NO-GO pending separate practitioner, topology, entitlement and recovery evidence",
              "executions": execs}
    minimum_scenarios = len(run.get("selected_skills", [])) * 3
    minimum_executions = minimum_scenarios * THRESHOLDS["repeats"]
    result["minimums_met"] = bool(minimum_scenarios and result["skill_scenarios"] >= minimum_scenarios
                                  and result["skill_executions"] >= minimum_executions)
    if not result["minimums_met"]:
        blocking.append("selected-scope scenario/execution minimum not met")
    verdict = "FAIL" if blocking else ("INCOMPLETE - NOT RUN items present"
                                      if counts[NOT_RUN] or missing_evidence else "PASS")
    result["verdict"] = verdict
    (run_dir / "score.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    md = [f"# Score report: {run['run_id']}", "", f"Verdict: **{verdict}**", "",
          f"Production release: **{result['release_status']}**", "",
          f"- Skill scenarios: {result['skill_scenarios']} (selected minimum {minimum_scenarios}); "
          f"skill executions: {result['skill_executions']} (minimum {minimum_executions})",
          f"- Routing executions: {rt['executions']}; observed {rt['observed']}; correct {rt['correct']}; rate {rt['rate']}",
          f"- Execution status: PASS {counts[PASS]}, FAIL {counts[FAIL]}, NOT RUN {counts[NOT_RUN]}",
          f"- Semantic grading: {result['semantic_grading']}. Precision: {result['precision']}.",
          "- A missing output, observation or grade is NOT RUN, never a pass.", "", "## Blocking failures", ""]
    md += [f"- {b}" for b in blocking] or ["- none observed (this is not a pass when items are NOT RUN)"]
    md += ["", "## Missing evidence", *[f"- {m}" for m in missing_evidence],
           "", "## Executions", "", "| Execution | Type | Status | Outcome | Semantic | Failed assertions |", "|---|---|---|---|---|---|"]
    for e in execs:
        fails = ", ".join(a["id"] for a in e["assertions"] if a["result"] == FAIL) or "-"
        md.append(f"| {e['execution']} | {e['type']} | {e['status']} | {e['outcome']} | {e['semantic']} | {fails} |")
    (run_dir / "score.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"{verdict}: PASS {counts[PASS]}, FAIL {counts[FAIL]}, NOT RUN {counts[NOT_RUN]}; "
          f"{len(blocking)} blocking; report {(run_dir / 'score.md').relative_to(ROOT)}")
    return 1 if blocking else (2 if counts[NOT_RUN] or missing_evidence else 0)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("compile")
    p = sub.add_parser("prepare")
    p.add_argument("--scope", choices=["pilot", "roadmap", "full", "all"], default="pilot")
    p.add_argument("--profile", default="default")
    p.add_argument("--repeats", type=int, default=3)
    p.add_argument("--run-id")
    s = sub.add_parser("score")
    s.add_argument("--run-dir", required=True)
    a = ap.parse_args()
    if a.cmd == "compile":
        rows = compile_cases()
        print(f"tests/cases.jsonl: {sum(r['type'] == 'skill' for r in rows)} skill cases, "
              f"{sum(r['type'] == 'routing' for r in rows)} routing cases")
        return 0
    if a.cmd == "prepare":
        rd = prepare(a.scope, a.profile, a.repeats, a.run_id)
        run = json.loads((rd / "run.json").read_text(encoding="utf-8"))
        print(f"prepared {rd.relative_to(ROOT)}: {run['skill_cases']} skill + {run['routing_cases']} routing cases, "
              f"{run['executions_planned']} executions planned")
        return 0
    return score(Path(a.run_dir) if Path(a.run_dir).is_absolute() else ROOT / a.run_dir)


if __name__ == "__main__":
    sys.exit(main())
