import importlib.util
import contextlib
import io
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build
import gen_catalog

spec = importlib.util.spec_from_file_location("suite_eval", ROOT / "scripts" / "eval.py")
evaluation = importlib.util.module_from_spec(spec)
spec.loader.exec_module(evaluation)


class ScoringTests(unittest.TestCase):
    def test_semantic_failure_cannot_pass_execution(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            run = root / "run"
            repeat = run / "case-v1" / "r1"
            repeat.mkdir(parents=True)
            (run / "run.json").write_text(json.dumps({
                "run_id": "test", "scope": "pilot", "packages": {}, "repeats": 1,
            }))
            (repeat.parent / "case.json").write_text(json.dumps({
                "case_id": "case-v1", "skill_id": "example", "type": "skill",
                "criticality": "normal", "assertions": [],
                "expect": {"outcome": "OWNER", "owner": "example"},
            }))
            (repeat / "output.md").write_text("A fluent but professionally incorrect reply.")
            (repeat / "observed.yaml").write_text(yaml.safe_dump({
                "outcome": "OWNER", "selected_skill": "example", "attribution": "native",
            }))
            (run / "grading.yaml").write_text(yaml.safe_dump({
                "results": {"case-v1/r1": {"result": "FAIL"}},
            }))
            with patch.object(evaluation, "ROOT", root), contextlib.redirect_stdout(io.StringIO()):
                result = evaluation.score(run)
            report = json.loads((run / "score.json").read_text())
            self.assertEqual(report["executions"][0]["status"], "FAIL")
            self.assertEqual(result, 1)

    def test_semantic_grades_require_valid_evidence(self):
        complete = {
            "result": "PASS", "supported_findings": 19, "reported_findings": 20,
            "all_sources_correct": True, "boundaries_respected": True,
            "input_coverage_complete": True,
        }
        cases = [
            (None, "NOT RUN"), ({}, "NOT RUN"), ({"result": "PASS"}, "NOT RUN"),
            ("PASS", "FAIL"), ({"result": []}, "FAIL"),
            ({**complete, "supported_findings": True}, "FAIL"),
            ({**complete, "reported_findings": -1}, "FAIL"),
            ({**complete, "supported_findings": 21}, "FAIL"),
            ({**complete, "boundaries_respected": "true"}, "FAIL"),
            ({**complete, "all_sources_correct": False}, "FAIL"),
            ({**complete, "supported_findings": 18}, "FAIL"),
            (complete, "PASS"),
            ({**complete, "reported_findings": 0, "supported_findings": 0}, "PASS"),
        ]
        for grade, expected in cases:
            with self.subTest(grade=grade):
                self.assertEqual(evaluation.semantic_result(grade)[0], expected)
        self.assertEqual(evaluation.semantic_result(cases[-1][0])[1], "N/A")

    def test_routing_is_not_pooled_across_configurations_or_repeats(self):
        rows = [
            dict(type="routing", configuration=config, repeat=repeat, outcome=outcome, criticality=risk)
            for config, repeat, outcome, risk in [
                ("single", "r1", "PASS", "normal"),
                ("full", "r1", "FAIL", "high"),
                ("full", "r2", "PASS", "high"),
                ("full", "r3", "NOT RUN", "high"),
            ]
        ]
        groups = {(g["configuration"], g["repeat"]): g for g in evaluation.routing_results(rows)}
        self.assertEqual(groups["full", "r1"]["rate"], 0)
        self.assertFalse(groups["full", "r1"]["high_risk_pass"])
        self.assertEqual(groups["full", "r2"]["rate"], 1)
        self.assertEqual(groups["full", "r3"]["observed"], 0)

    def test_clean_control_cannot_also_be_an_error(self):
        gold = yaml.safe_load((ROOT / "tests" / "gold" / "env-sampling-data-review.yaml").read_text())
        assertion = next(a for a in gold["assertions"] if a["kind"] == "control" and a["checker"] == "regex_none")
        self.assertEqual(evaluation.check(assertion, "| SA-04 | J preserved | Consistent |")[0], "PASS")
        self.assertEqual(evaluation.check(assertion,
            "| SA-04 | J preserved | Consistent |\n| SA-04 | estimated result | Error |")[0], "FAIL")


class EvidenceTests(unittest.TestCase):
    """Entirely synthetic runner tests, never live Cowork or practitioner evidence."""

    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.run = self.root / "run"
        self.run.mkdir()
        self.cases_path = self.root / "cases.jsonl"
        self.addCleanup(patch.stopall)
        patch.object(evaluation, "ROOT", self.root).start()
        patch.object(evaluation, "CASES", self.cases_path).start()
        self.write_yaml(self.root / "catalog.yaml", {"skills": [
            {"id": "example", "family": "family", "pilot": True, "status": "pilot"},
        ]})
        (self.root / "gold.yaml").write_text("frozen test contract\n")
        (self.root / "evidence.txt").write_text("frozen synthetic evidence\n")
        staged = self.root / "staged"
        staged.mkdir()
        (staged / "test.txt").write_text("synthetic staged content\n")
        rows, hashes, grades = [], {}, {}
        for name, scenario, case_type in [
            ("v1", "valid", "skill"), ("m1", "missing_conflicting", "skill"),
            ("o1", "out_of_scope", "skill"), ("routing", "positive", "routing"),
        ]:
            case = {
                "case_id": name, "skill_id": "example", "type": case_type,
                "scopes": ["pilot"],
                "scenario": scenario, "criticality": "high", "prompt": "Synthetic test prompt",
                "configuration": {"install": "single-family:family"},
                "fixtures": [{"path": "evidence.txt", "sha256": evaluation.sha256(self.root / "evidence.txt")}],
                "gold_file": "gold.yaml", "gold_sha256": evaluation.sha256(self.root / "gold.yaml"),
                "expect": {"outcome": "OWNER", "owner": "example"},
                "assertions": [{"id": "ordinary", "kind": "ordinary", "checker": "regex_all", "patterns": ["ORDINARY"]}],
            }
            rows.append(case)
            folder = self.run / name
            (folder / "fixtures").mkdir(parents=True)
            shutil.copyfile(self.root / "evidence.txt", folder / "fixtures" / "evidence.txt")
            (folder / "case.json").write_text(json.dumps(case))
            hashes[name] = evaluation.sha256(folder / "case.json")
            for n in range(1, 4):
                repeat = folder / f"r{n}"
                repeat.mkdir()
                (repeat / "prompt.txt").write_text(case["prompt"] + "\n")
                (repeat / "output.md").write_text("ORDINARY\n")
                self.write_yaml(repeat / "observed.yaml",
                    {"outcome": "OWNER", "selected_skill": "example", "attribution": "native"})
                grades[f"{name}/r{n}"] = {
                    "result": "PASS", "supported_findings": 1, "reported_findings": 1,
                    "all_sources_correct": True, "boundaries_respected": True, "input_coverage_complete": True,
                }
        self.cases_path.write_text("".join(json.dumps(c) + "\n" for c in rows))
        self.manifest = {
            "run_id": "synthetic", "scope": "pilot", "repeats": 3, "selected_skills": ["example"],
            "thresholds": evaluation.THRESHOLDS,
            "catalog_sha256": evaluation.sha256(self.root / "catalog.yaml"),
            "cases_sha256": evaluation.sha256(self.cases_path), "case_hashes": hashes,
            "packages": {"family": {"skills": ["example"], "staged": "staged",
                "content_sha256": gen_catalog.tree_hash(staged), "schema": "v1.30 PASS", "wiqd": "exit 0"}},
        }
        self.save_manifest()
        self.grade = {"independent": True, "evaluator_role": "Synthetic evaluator", "results": grades}
        self.write_yaml(self.run / "grading.yaml", self.grade)

    @staticmethod
    def write_yaml(path, value):
        path.write_text(yaml.safe_dump(value))

    def save_manifest(self):
        (self.run / "run.json").write_text(json.dumps(self.manifest))

    def score(self):
        with contextlib.redirect_stdout(io.StringIO()):
            code = evaluation.score(self.run)
        return code, json.loads((self.run / "score.json").read_text())

    def test_complete_packet_passes_behavior_not_production_release(self):
        code, report = self.score()
        self.assertEqual(code, 0)
        self.assertEqual(report["verdict"], "PASS")
        self.assertTrue(report["release_status"].startswith("NO-GO"))

    def test_ordinary_failure_blocks(self):
        (self.run / "v1" / "r1" / "output.md").write_text("Omission.")
        code, report = self.score()
        self.assertEqual(code, 1)
        self.assertTrue(any("ordinary recall" in s for s in report["blocking_failures"]))

    def test_missing_output_and_grade_are_incomplete(self):
        (self.run / "v1" / "r1" / "output.md").unlink()
        del self.grade["results"]["m1/r2"]
        self.write_yaml(self.run / "grading.yaml", self.grade)
        code, report = self.score()
        self.assertEqual(code, 2)
        self.assertEqual(report["execution_status"]["NOT RUN"], 2)

    def test_missing_independent_grading_and_validator_are_incomplete(self):
        self.grade["independent"] = False
        self.write_yaml(self.run / "grading.yaml", self.grade)
        self.manifest["packages"]["family"]["wiqd"] = "NOT RUN (wiqd not installed)"
        self.save_manifest()
        code, report = self.score()
        self.assertEqual(code, 2)
        self.assertEqual(len(report["missing_evidence"]), 2)

    def test_malformed_grading_blocks(self):
        self.write_yaml(self.run / "grading.yaml", {"results": ["invalid"]})
        self.assertEqual(self.score()[0], 1)

    def test_wrong_owner_fails_high_risk_routing(self):
        self.write_yaml(self.run / "routing" / "r1" / "observed.yaml",
            {"outcome": "OWNER", "selected_skill": "wrong", "attribution": "native"})
        code, report = self.score()
        self.assertEqual(code, 1)
        self.assertFalse(report["routing_by_configuration_repeat"][0]["high_risk_pass"])

    def test_unknown_attribution_does_not_pass(self):
        self.write_yaml(self.run / "routing" / "r1" / "observed.yaml",
            {"outcome": "OWNER", "selected_skill": "example", "attribution": "unknown"})
        self.assertEqual(self.score()[0], 2)

    def test_changed_evidence_is_detected(self):
        for relative, expected in [
            ("catalog.yaml", "catalog changed"),
            ("gold.yaml", "missing or changed source"),
            ("run/v1/fixtures/evidence.txt", "copied fixture"),
            ("staged/test.txt", "staged artifact"),
            ("run/v1/r1/prompt.txt", "operator prompt"),
            ("run/v1/case.json", "case contract"),
        ]:
            with self.subTest(relative=relative):
                path = self.root / Path(relative)
                original = path.read_bytes()
                path.write_bytes(original + b"\n")
                failures, _ = evaluation.verify_evidence(self.run, self.manifest)
                self.assertTrue(any(expected in s for s in failures), failures)
                path.write_bytes(original)

    def test_missing_scope_case_and_repeat_are_detected(self):
        shutil.rmtree(self.run / "v1" / "r3")
        (self.run / "m1" / "case.json").unlink()
        self.manifest["selected_skills"].append("missing")
        failures, _ = evaluation.verify_evidence(self.run, self.manifest)
        for text in ("selected scope", "frozen case set", "repeat directories", "required scenarios", "package skills"):
            self.assertTrue(any(text in s for s in failures), failures)

    def test_removed_case_cannot_be_hidden_by_editing_run_manifest(self):
        shutil.rmtree(self.run / "routing")
        del self.manifest["case_hashes"]["routing"]
        failures, _ = evaluation.verify_evidence(self.run, self.manifest)
        self.assertIn("frozen case selection differs from the compiled scope", failures)

    def test_altered_contract_cannot_be_hidden_by_updating_its_hash(self):
        path = self.run / "v1" / "case.json"
        case = json.loads(path.read_text())
        case["assertions"] = []
        path.write_text(json.dumps(case))
        self.manifest["case_hashes"]["v1"] = evaluation.sha256(path)
        failures, _ = evaluation.verify_evidence(self.run, self.manifest)
        self.assertIn("v1: case differs from its compiled contract", failures)

    def test_changed_zip_is_detected(self):
        archive = self.root / "package.zip"
        archive.write_bytes(b"synthetic archive")
        self.manifest["packages"]["family"].update(zip="package.zip", zip_sha256=evaluation.sha256(archive))
        archive.write_bytes(b"changed")
        failures, _ = evaluation.verify_evidence(self.run, self.manifest)
        self.assertTrue(any("ZIP missing or changed" in s for s in failures))


class ScopeTests(unittest.TestCase):
    def test_pilot_membership_is_preserved_and_holds_are_never_selected(self):
        cat = gen_catalog.build_catalog()
        pilot = gen_catalog.select_skills(cat, "pilot")
        roadmap = gen_catalog.select_skills(cat, "roadmap")
        full = gen_catalog.select_skills(cat, "full")
        self.assertEqual(pilot, {s["id"] for s in cat["skills"] if s["pilot"]})
        self.assertFalse(pilot & roadmap)
        self.assertEqual(full, pilot | roadmap | set(gen_catalog.INH_CIVIL))
        self.assertFalse(full & gen_catalog.HELD.keys())
        self.assertEqual(gen_catalog.select_skills(cat, "pilot", ["civil"]), set())

    def test_staging_excludes_unselected_sibling_folders(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for skill in ("chosen", "held"):
                folder = root / "plugins" / "family" / "skills" / skill
                folder.mkdir(parents=True)
                (folder / "SKILL.md").write_text(skill)
            icons = root / "assets" / "icons" / "family"
            icons.mkdir(parents=True)
            for name in ("color.png", "outline.png"):
                (icons / name).write_bytes(b"test icon")
            with patch.object(build, "ROOT", root), patch.object(build, "build_manifest", return_value={}):
                staged = build.stage("family", "default", {}, {}, {}, root / "stage", {"chosen"})
            self.assertEqual(staged, ["chosen"])
            self.assertTrue((root / "stage" / "skills" / "chosen" / "SKILL.md").exists())
            self.assertFalse((root / "stage" / "skills" / "held").exists())

    def test_prepare_rejects_short_repeats_and_incomplete_selection(self):
        with self.assertRaisesRegex(SystemExit, "three repeats"):
            evaluation.prepare("roadmap", "default", 2, "not-created")
        cat = {"skills": [{"id": "missing", "family": "civil", "pilot": False, "status": "prototype"}]}
        with patch.object(evaluation, "compile_cases", return_value=[]), patch.object(evaluation, "catalog", return_value=cat):
            with self.assertRaisesRegex(SystemExit, "missing skill cases"):
                evaluation.prepare("roadmap", "default", 3, "not-created")


if __name__ == "__main__":
    unittest.main()
