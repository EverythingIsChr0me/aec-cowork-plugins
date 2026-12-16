"""Generate catalog.yaml (PLAN.md sections 3-5): families, 48 candidate skills, 50 roles.

Static ownership data lives here. Selected role evidence (fixture_ids, assertion_ids, review_boundary) is read
from tests/gold/*.yaml and the role templates so the catalog cannot drift from the gold files.
Run after changing gold or templates:  python scripts/gen_catalog.py
The build re-derives the same evidence and fails if catalog.yaml is stale.
"""
from __future__ import annotations

import sys
import hashlib
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]

FAMILIES = [
    # id, display name, manifest short name, icon motif, pilot
    ("civil", "Civil Engineering for Cowork", "Civil Engineering for Cowork", "hard hat and drafting triangle (inherited Civil artwork)", False),
    ("structural", "Structural for Cowork", "Structural for Cowork", "I-beam cross-section", False),
    ("geotechnical", "Geotechnical for Cowork", "Geotechnical for Cowork", "ground layers with a borehole", False),
    ("environmental", "Environmental for Cowork", "Environmental for Cowork", "leaf with a water drop", False),
    ("building-systems", "Building Systems for Cowork", "Building Systems for Cowork", "pipe elbow with a lightning bolt", True),
    ("architecture", "Architecture for Cowork", "Architecture for Cowork", "building elevation", False),
    ("design-production", "Design Production for Cowork", "Design Production for Cowork", "wireframe cube", True),
    ("planning-geospatial", "Planning & GIS for Cowork", "Planning & GIS for Cowork", "folded map with a crosshair", False),
    ("project-delivery", "Project Delivery for Cowork", "Project Delivery for Cowork", "crossed hammer and wrench (inherited AEC artwork)", True),
    ("construction-controls", "Construction Controls for Cowork", "Construction Ops for Cowork", "clipboard with a check", True),
]

INH_CIVIL = ["civil-ahj-screening", "civil-site-grading-viewer", "civil-caltrans-plan-review", "civil-pdf-markup-standards",
             "civil-project-dashboard", "civil-utilization-planner", "civil-timesheet-tracker"]
INH_AEC = {
    "project-delivery": ["aec-rfp-go-no-go", "aec-proposal-compliance", "aec-rfi-assistant", "aec-meeting-minutes", "aec-lessons-learned"],
    "design-production": ["aec-spec-section-review", "aec-design-qaqc-review"],
    "construction-controls": ["aec-submittal-review", "aec-change-order-analysis", "aec-daily-report", "aec-safety-jha", "aec-punch-closeout"],
}
NEW = [  # id, family, priority, pilot
    ("civil-jurisdiction-plan-review", "civil", "P1", False),
    ("civil-transportation-study-brief", "civil", "P1", False),
    ("civil-drainage-report-review", "civil", "P1", False),
    ("struct-design-basis-review", "structural", "P1", False),
    ("struct-inspection-evidence", "structural", "P1", False),
    ("struct-interface-review", "structural", "P2", False),
    ("geo-investigation-data-review", "geotechnical", "P1", False),
    ("geo-ground-conditions-summary", "geotechnical", "P1", False),
    ("geo-recommendations-tracker", "geotechnical", "P2", False),
    ("env-permit-evidence", "environmental", "P1", False),
    ("env-sampling-data-review", "environmental", "P1", False),
    ("env-site-conceptual-summary", "environmental", "P2", False),
    ("env-monitoring-remediation-report", "environmental", "P2", False),
    ("mep-design-coordination-review", "building-systems", "P1", True),
    ("mep-equipment-tag-check", "building-systems", "P1", True),
    ("mep-commissioning-evidence", "building-systems", "P1", True),
    ("arch-program-brief", "architecture", "P1", False),
    ("arch-finish-material-register", "architecture", "P1", False),
    ("arch-design-review-brief", "architecture", "P2", False),
    ("production-bim-issue-triage", "design-production", "P1", True),
    ("production-information-delivery-check", "design-production", "P1", True),
    ("planning-policy-alternatives-brief", "planning-geospatial", "P1", False),
    ("planning-survey-gis-handoff", "planning-geospatial", "P1", False),
    ("planning-consultation-summary", "planning-geospatial", "P2", False),
    ("delivery-risk-decision-register", "project-delivery", "P1", True),
    ("controls-estimate-cost-review", "construction-controls", "P1", True),
    ("controls-timeline-update-review", "construction-controls", "P1", True),
    ("controls-document-register", "construction-controls", "P1", True),
    ("controls-integrated-variance-brief", "construction-controls", "P1", True),
]
ROLES = [  # id, title, family, primary skill, pilot
    ("civil-engineer", "Civil engineer", "civil", "civil-ahj-screening", False),
    ("site-development-engineer", "Site development engineer", "civil", "civil-ahj-screening", False),
    ("roadway-engineer", "Roadway engineer", "civil", "civil-jurisdiction-plan-review", False),
    ("transportation-engineer", "Transportation engineer", "civil", "civil-transportation-study-brief", False),
    ("traffic-engineer", "Traffic engineer", "civil", "civil-transportation-study-brief", False),
    ("drainage-engineer", "Drainage engineer", "civil", "civil-drainage-report-review", False),
    ("water-resources-engineer", "Water resources engineer", "civil", "civil-drainage-report-review", False),
    ("structural-engineer", "Structural engineer", "structural", "struct-design-basis-review", False),
    ("bridge-engineer", "Bridge engineer", "structural", "struct-inspection-evidence", False),
    ("seismic-engineer", "Seismic engineer", "structural", "struct-design-basis-review", False),
    ("geotechnical-engineer", "Geotechnical engineer", "geotechnical", "geo-investigation-data-review", False),
    ("engineering-geologist", "Engineering geologist", "geotechnical", "geo-ground-conditions-summary", False),
    ("geotechnical-field-engineer", "Geotechnical field engineer", "geotechnical", "geo-investigation-data-review", False),
    ("environmental-engineer", "Environmental engineer", "environmental", "env-permit-evidence", False),
    ("environmental-scientist", "Environmental scientist", "environmental", "env-sampling-data-review", False),
    ("remediation-specialist", "Remediation specialist", "environmental", "env-monitoring-remediation-report", False),
    ("ecologist", "Ecologist", "environmental", "env-site-conceptual-summary", False),
    ("hydrogeologist", "Hydrogeologist", "environmental", "env-site-conceptual-summary", False),
    ("mechanical-engineer", "Mechanical engineer", "building-systems", "mep-design-coordination-review", True),
    ("electrical-engineer", "Electrical engineer", "building-systems", "mep-design-coordination-review", True),
    ("plumbing-engineer", "Plumbing engineer", "building-systems", "mep-design-coordination-review", True),
    ("fire-protection-engineer", "Fire protection engineer", "building-systems", "mep-design-coordination-review", True),
    ("commissioning-engineer", "Commissioning engineer", "building-systems", "mep-commissioning-evidence", True),
    ("architect", "Architect", "architecture", "arch-program-brief", False),
    ("project-architect", "Project architect", "architecture", "arch-design-review-brief", False),
    ("architectural-designer", "Architectural designer", "architecture", "arch-program-brief", False),
    ("landscape-architect", "Landscape architect", "architecture", "arch-finish-material-register", False),
    ("interior-designer", "Interior designer", "architecture", "arch-finish-material-register", False),
    ("civil-designer", "Civil designer", "design-production", "aec-design-qaqc-review", True),
    ("cad-technician", "CAD technician", "design-production", "aec-design-qaqc-review", True),
    ("architectural-drafter", "Architectural drafter", "design-production", "aec-design-qaqc-review", True),
    ("bim-modeler", "BIM modeler", "design-production", "production-bim-issue-triage", True),
    ("bim-coordinator", "BIM coordinator", "design-production", "production-bim-issue-triage", True),
    ("bim-manager", "BIM manager", "design-production", "production-information-delivery-check", True),
    ("urban-planner", "Urban planner", "planning-geospatial", "planning-policy-alternatives-brief", False),
    ("transportation-planner", "Transportation planner", "planning-geospatial", "planning-policy-alternatives-brief", False),
    ("environmental-planner", "Environmental planner", "planning-geospatial", "planning-policy-alternatives-brief", False),
    ("land-surveyor", "Land surveyor", "planning-geospatial", "planning-survey-gis-handoff", False),
    ("gis-analyst", "GIS analyst", "planning-geospatial", "planning-survey-gis-handoff", False),
    ("project-engineer", "Project engineer", "project-delivery", "delivery-risk-decision-register", True),
    ("project-manager", "Project manager", "project-delivery", "delivery-risk-decision-register", True),
    ("program-manager", "Program manager", "project-delivery", "delivery-risk-decision-register", True),
    ("design-manager", "Design manager", "project-delivery", "delivery-risk-decision-register", True),
    ("construction-manager", "Construction manager", "project-delivery", "delivery-risk-decision-register", True),
    ("construction-inspector", "Construction inspector", "construction-controls", "aec-daily-report", True),
    ("resident-engineer", "Resident engineer", "construction-controls", "aec-daily-report", True),
    ("cost-estimator", "Cost estimator", "construction-controls", "controls-estimate-cost-review", True),
    ("scheduler", "Scheduler", "construction-controls", "controls-timeline-update-review", True),
    ("project-controls-specialist", "Project controls specialist", "construction-controls", "controls-integrated-variance-brief", True),
    ("document-controller", "Document controller", "construction-controls", "controls-document-register", True),
]

HELD = {
    "struct-interface-review": "Distinct interface deliverable versus basis/MEP/BIM workflows not yet demonstrated.",
    "arch-design-review-brief": "Distinct option-review value versus programming/QA/decision workflows not yet demonstrated.",
}


def select_skills(cat: dict, scope: str, families: list[str] | None = None) -> set[str]:
    if scope not in {"pilot", "roadmap", "full", "all"}:
        raise ValueError(f"unknown scope: {scope}")
    selected = {
        s["id"] for s in cat["skills"]
        if (s["pilot"] if scope == "pilot" else
            s.get("status") == "prototype" if scope == "roadmap" else
            s.get("decision") != "HOLD")
    }
    if families is not None:
        selected &= {s["id"] for s in cat["skills"] if s["family"] in families}
    return selected


def tree_hash(path: Path) -> str:
    digest = hashlib.sha256()
    for file in sorted(p for p in path.rglob("*") if p.is_file()):
        digest.update(file.relative_to(path).as_posix().encode())
        digest.update(b"\0")
        digest.update(hashlib.sha256(file.read_bytes()).digest())
    return digest.hexdigest()


def load_gold() -> dict[str, dict]:
    gold = {}
    for p in sorted((ROOT / "tests" / "gold").glob("*.yaml")):
        g = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
        gold[g.get("skill_id", p.stem)] = g
    return gold


def role_evidence(role: str, skill: str, family: str, gold: dict) -> dict:
    tpl = Path("plugins") / family / "skills" / skill / "references" / "roles" / f"{role}.md"
    boundary = None
    if (ROOT / tpl).exists():
        for line in (ROOT / tpl).read_text(encoding="utf-8").splitlines():
            if line.lower().startswith("reviewer role:"):
                boundary = line.split(":", 1)[1].strip()
    g = gold.get(skill, {})
    a_ids = [a["id"] for a in g.get("assertions", []) if a.get("kind") == "role" and role in (a.get("role_ids") or [])]
    fx = {a["fixture"] for a in g.get("assertions", []) if a["id"] in a_ids and a.get("fixture")}
    for c in g.get("cases", []):
        if role in (c.get("role_ids") or []):
            fx.update(c.get("fixtures") or [])
    return {"role_template_path": tpl.as_posix(), "fixture_ids": sorted(fx), "assertion_ids": a_ids,
            "review_boundary": boundary or "MISSING"}


def build_catalog() -> dict:
    gold = load_gold()
    skills = []
    for s in INH_CIVIL:
        skills.append({"id": s, "family": "civil", "origin": "inherited-civil", "priority": "inherited",
                       "status": "carry-forward", "pilot": False, "aliases": []})
    for fam, ids in INH_AEC.items():
        for s in ids:
            skills.append({"id": s, "family": fam, "origin": "inherited-aec", "priority": "inherited",
                           "status": "pilot", "pilot": True, "aliases": []})
    for s, fam, pri, pilot in NEW:
        skills.append({"id": s, "family": fam, "origin": "new", "priority": pri,
                       "status": "pilot" if pilot else ("backlog" if s in HELD else "prototype"),
                       "decision": "HOLD" if s in HELD else "GO",
                       "decision_basis": HELD.get(s, "Bounded document workflow; live usefulness and release evidence NOT RUN."),
                       "evaluation_status": "NOT RUN", "pilot": pilot, "aliases": []})
    roles = []
    for rid, title, fam, skill, pilot in ROLES:
        r = {"id": rid, "title": title, "family_id": fam, "primary_skill_id": skill, "pilot": pilot}
        if skill not in HELD:
            r.update(role_evidence(rid, skill, fam, gold))
            r["status"] = "pilot" if pilot else "prototype"
        else:
            r.update({"role_template_path": None, "fixture_ids": [], "assertion_ids": [], "review_boundary": None,
                      "status": "not-yet-covered"})
        roles.append(r)
    fams = []
    for fid, name, short, motif, pilot in FAMILIES:
        fs = [s["id"] for s in skills if s["family"] == fid]
        fams.append({"id": fid, "display_name": name, "short_name": short, "pilot": pilot,
                     "status": "pilot" if pilot else "prototype",
                     "icon": {"motif": motif, "color": f"assets/icons/{fid}/color.png",
                              "outline": f"assets/icons/{fid}/outline.png"},
                     "skills": fs, "roles": [r[0] for r in ROLES if r[2] == fid]})
    result = {"suite": {"name": "AEC Cowork Suite", "version": "0.2.0-roadmap", "scope": "prototype",
                      "pilot_families": [f[0] for f in FAMILIES if f[4]]},
            "families": fams, "skills": skills, "roles": roles}
    result["suite"]["scopes"] = {scope: sorted(select_skills(result, scope))
                                for scope in ("pilot", "roadmap", "full")}
    return result


HEADER = """# Generated by scripts/gen_catalog.py - edit that script, then regenerate.
# Canonical skill ownership, role coverage and icon paths (PLAN.md sections 3-6).
# Package identity and versions live in plugins/<family>/plugin.yaml (overridable per profile).
# Inherited civil- and aec- IDs are permanent; aliases are documentation only.
"""


def main() -> int:
    cat = build_catalog()
    (ROOT / "catalog.yaml").write_text(HEADER + yaml.safe_dump(cat, sort_keys=False, width=120), encoding="utf-8", newline="\n")
    n = len(cat["skills"]); r = len(cat["roles"])
    print(f"catalog.yaml: {len(cat['families'])} families, {n} skills ({sum(s['pilot'] for s in cat['skills'])} pilot), "
          f"{r} roles ({sum(x['pilot'] for x in cat['roles'])} pilot)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
