"""AEC Cowork Suite build: stage, lint, validate and package one ZIP per family/profile.

  python scripts/build.py --plugin project-delivery --profile <firm>
  python scripts/build.py --all --profile default --no-zip      (--all = the pilot families in catalog.yaml)

Per family: copy plugins/<family>/skills to build/<profile>/<family>/skills, inject the rendered firm profile and
the shared references into every skill's references/, render icons, write manifest.json (schema v1.30, the
version the Phase 0 probes were accepted with), lint (existing local limits, not verified service limits),
validate the schema, run wiqd if present (otherwise record NOT RUN), and write a deterministic ZIP to
dist/<profile>/<zip>.zip. Suite-level checks: registry-based skill ownership from catalog.yaml, unique package
IDs, legacy AEC ID never reused, catalog freshness against the gold files, and the build-enforced role contract
for roles whose primary skill belongs to the selected scope. Evidence declarations are not live evaluation.
Deployment profiles (anything but 'default') fail on placeholder identity or publisher URLs.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import re
import shutil
import subprocess
import sys
import uuid
import zipfile
from pathlib import Path

import yaml
from jsonschema import Draft4Validator
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import gen_catalog  # noqa: E402
import make_icons  # noqa: E402

SCHEMA_VERSION = "1.30"
SCHEMA_URL = f"https://developer.microsoft.com/json-schemas/teams/v{SCHEMA_VERSION}/MicrosoftTeams.schema.json"
SCHEMA_FILE = ROOT / "tools" / "schema" / f"MicrosoftTeams.v{SCHEMA_VERSION}.schema.json"
LEGACY_AEC_ID = "5c164bd2-82c1-4375-b989-0a25e1a52b24"
CIVIL_ID = "a64f17d0-1c71-4998-9710-94c7f893736c"
PLACEHOLDER_ID = "00000000-0000-4000-8000-000000000000"
MAX_DESC, MAX_BODY_CHARS, WARN_BODY_CHARS = 1024, 20000, 15000
MAX_COMPANION_FILES, MAX_FILE_BYTES, MAX_SKILL_BYTES, MAX_SKILLS = 20, 5 * 1024 * 1024, 10 * 1024 * 1024, 20
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
PATH_RE = re.compile(r"^[A-Za-z0-9 _.!/-]+$")
RESERVED = {"con", "prn", "aux", "nul", *(f"com{i}" for i in range(1, 10)), *(f"lpt{i}" for i in range(1, 10))}
REF_RE = re.compile(r"references/([A-Za-z0-9_./-]+\.md)")
SKILL_TOKEN_RE = re.compile(r"\b(?:aec|civil|controls|production|mep|delivery|struct|geo|env|arch|planning)-[a-z0-9-]*[a-z0-9]")
CHECKERS = {"row_all", "regex_all", "regex_any", "regex_none", "footer"}
KINDS = {"critical", "ordinary", "control", "boundary", "structure", "role", "handoff", "refusal"}
OUTCOMES = {"OWNER", "CLARIFY", "REFUSE", "HANDOFF"}
FOOTER = "Draft for professional review - not a professional determination."
ZIP_TIME = (2026, 1, 1, 0, 0, 0)


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.notes: list[str] = []

    def err(self, m: str) -> None:
        self.errors.append(m)

    def warn(self, m: str) -> None:
        self.warnings.append(m)


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def yload(p: Path):
    return yaml.safe_load(p.read_text(encoding="utf-8")) or {}


# ---------------------------------------------------------------- profile ---

def deep_merge(base, over):
    if isinstance(base, dict) and isinstance(over, dict):
        out = copy.deepcopy(base)
        for k, v in over.items():
            out[k] = deep_merge(base[k], v) if k in base else copy.deepcopy(v)
        return out
    return copy.deepcopy(over)


def load_family(fam: str, profile: str) -> tuple[dict, dict, dict]:
    """Return (plugin.yaml, firm profile data, package identity) for a family and profile."""
    plugin = yload(ROOT / "plugins" / fam / "plugin.yaml")
    base_rel = plugin.get("firm_profile", "config/firm-profile.yaml")
    firm = yload(ROOT / base_rel)
    pkg = copy.deepcopy(plugin["package"])
    if profile != "default":
        suffix = ".civil" if fam == "civil" else ""
        ov_path = ROOT / "config" / "profiles" / f"{profile}{suffix}.yaml"
        main_ov = ROOT / "config" / "profiles" / f"{profile}.yaml"
        if not ov_path.exists():
            sys.exit(f"profile overlay not found: {ov_path}")
        firm = deep_merge(firm, yload(ov_path))
        packages = yload(main_ov).get("packages", {})
        pkg = deep_merge(pkg, packages.get("_all", {}))
        pkg = deep_merge(pkg, packages.get(fam, {}))
    for k in ("package", "packages"):
        firm.pop(k, None)          # identity is never rendered into skills
    return plugin, firm, pkg


ACRONYMS = {"rfi", "pco", "gmp", "oac", "url", "id", "jha", "qaqc", "ahj", "gis", "bim", "mep"}


def _title(key: str) -> str:
    if key != key.lower():
        return key
    words = [w.upper() if w in ACRONYMS else w for w in key.replace("_", " ").split()]
    text = " ".join(words).replace("go no go", "go/no-go")
    return text[:1].upper() + text[1:]


def _cell(v) -> str:
    if isinstance(v, list):
        v = "; ".join(str(x) for x in v)
    return str(v).replace("|", "/").replace("\n", " ").strip()


def _render(value, level: int, lines: list[str]) -> None:
    if isinstance(value, dict):
        for k, v in value.items():
            if isinstance(v, (str, int, float, bool)) or v is None:
                lines.append(f"- **{_title(str(k))}:** {_cell(v)}")
            elif isinstance(v, list) and all(not isinstance(x, (dict, list)) for x in v):
                lines.append(f"- **{_title(str(k))}:**")
                lines.extend(f"  - {_cell(x)}" for x in v)
            else:
                lines += ["", f"{'#' * min(level + 1, 6)} {_title(str(k))}", ""]
                _render(v, level + 1, lines)
                lines.append("")
    elif isinstance(value, list):
        if value and all(isinstance(x, dict) for x in value):
            cols: list[str] = []
            for row in value:
                cols.extend(c for c in row if c not in cols)
            lines.append("| " + " | ".join(_title(c) for c in cols) + " |")
            lines.append("|" + "---|" * len(cols))
            lines.extend("| " + " | ".join(_cell(r.get(c, "")) for c in cols) + " |" for r in value)
        else:
            lines.extend(f"- {_cell(x)}" for x in value)
    else:
        lines.append(_cell(value))


def render_profile_md(firm: dict, profile: str) -> str:
    lines = ["# Firm profile", "",
             "These are the conventions of the organization using this toolkit. Apply them",
             "to every output: perspective, numbering, codes, disciplines, terminology.",
             "Where a supplied project document conflicts with this profile, follow the",
             "project document and note the difference under Open questions / assumptions.", "",
             f"Profile: `{profile}`. Generated by scripts/build.py from config/ - do not edit here.", ""]
    for k, v in firm.items():
        lines += [f"## {_title(k)}", ""]
        _render(v, 2, lines)
        lines.append("")
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).rstrip() + "\n"


# ---------------------------------------------------------------- staging ---

def shared_refs(plugin: dict) -> list[Path]:
    rel = plugin.get("shared_references")
    files = sorted((ROOT / rel).glob("*.md")) if rel else sorted((ROOT / "shared" / "references").glob("*.md"))
    names = {f.name for f in files}
    if (ROOT / "shared" / "references" / "data-boundaries.md").exists() and "data-boundaries.md" not in names:
        files.append(ROOT / "shared" / "references" / "data-boundaries.md")
    return files


def stage(fam: str, profile: str, plugin: dict, firm: dict, pkg: dict, out: Path,
          selected: set[str] | None = None) -> list[str]:
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    src = ROOT / "plugins" / fam / "skills"
    skills = sorted(selected if selected is not None else (p.name for p in src.iterdir() if p.is_dir()))
    for skill in skills:
        shutil.copytree(src / skill, out / "skills" / skill)
    md = render_profile_md(firm, profile)
    for s in skills:
        ref = out / "skills" / s / "references"
        ref.mkdir(exist_ok=True)
        (ref / "firm-profile.md").write_text(md, encoding="utf-8", newline="\n")
        for f in shared_refs(plugin):
            shutil.copyfile(f, ref / f.name)
    icon_src = ROOT / "assets" / "icons" / fam
    if not (icon_src / "color.png").exists():
        make_icons.make_icons(fam, icon_src)
    for n in ("color.png", "outline.png"):
        shutil.copyfile(icon_src / n, out / n)
    (out / "manifest.json").write_text(json.dumps(build_manifest(pkg, skills), indent=2) + "\n",
                                       encoding="utf-8", newline="\n")
    return skills


def build_manifest(pkg: dict, skills: list[str]) -> dict:
    return {
        "$schema": SCHEMA_URL,
        "manifestVersion": SCHEMA_VERSION,
        "version": str(pkg["version"]),
        "id": str(pkg["id"]),
        "developer": {"name": pkg["developer_name"], "websiteUrl": pkg["website_url"],
                      "privacyUrl": pkg["privacy_url"], "termsOfUseUrl": pkg["terms_url"]},
        "name": {"short": pkg["name_short"], "full": pkg["name_full"]},
        "description": {"short": pkg["description_short"], "full": " ".join(str(pkg["description_full"]).split())},
        "icons": {"color": "color.png", "outline": "outline.png"},
        "accentColor": pkg["accent_color"],
        "agentSkills": [{"folder": f"./skills/{s}"} for s in skills],
    }


# ------------------------------------------------------------------- lint ---

def parse_skill(path: Path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return None, text, "SKILL.md does not start with YAML frontmatter"
    parts = re.split(r"^---\s*$", text, maxsplit=2, flags=re.M)
    if len(parts) < 3:
        return None, text, "frontmatter is not closed with ---"
    try:
        return yaml.safe_load(parts[1]) or {}, parts[2], None
    except yaml.YAMLError as e:
        return None, text, f"frontmatter YAML error: {e}"


def lint_package(fam: str, stage_dir: Path, skills: list[str], firm: dict, pkg: dict, deploy: bool,
                 known_ids: set[str], rep: Report) -> dict:
    stats: dict[str, dict] = {}
    m = json.loads((stage_dir / "manifest.json").read_text(encoding="utf-8"))
    declared = [e["folder"] for e in m.get("agentSkills", [])]
    expected = [f"./skills/{s}" for s in skills]
    if len(declared) > MAX_SKILLS:
        rep.err(f"{fam}: manifest declares {len(declared)} skills; local max is {MAX_SKILLS}")
    if sorted(declared) != sorted(expected):
        rep.err(f"{fam}: manifest agentSkills do not match skill folders")
    weights = [c.get("weight", 0) for c in firm.get("pursuit", {}).get("criteria", [])]
    if weights and sum(weights) != 100:
        rep.err(f"{fam}: pursuit.criteria weights sum to {sum(weights)}, expected 100")

    pid = str(pkg["id"])
    try:
        uuid.UUID(pid)
    except ValueError:
        rep.err(f"{fam}: package.id is not a GUID: {pid}")
    placeholders = []
    if pid == PLACEHOLDER_ID or pid.startswith("00000000"):
        placeholders.append("package.id")
    placeholders += [f"package.{k}" for k in ("developer_name", "website_url", "privacy_url", "terms_url")
                     if "REPLACE-ME" in str(pkg[k])]
    for p in placeholders:
        (rep.err if deploy else rep.warn)(f"{fam}: {p} is a placeholder"
                                          + (" - deployment profiles must set real identity" if deploy else ""))
    if pid == LEGACY_AEC_ID:
        rep.err(f"{fam}: reuses the legacy AEC app ID {LEGACY_AEC_ID}; it is kept only as the recovery baseline")
    if pid == CIVIL_ID and fam != "civil":
        rep.err(f"{fam}: uses the Civil app ID")
    for k in ("website_url", "privacy_url", "terms_url"):
        if not str(pkg[k]).startswith("https://"):
            rep.err(f"{fam}: package.{k} must be an https URL")
    if len(pkg["name_short"]) > 30:
        rep.err(f"{fam}: name_short exceeds 30 characters")
    if len(pkg["description_short"]) > 80:
        rep.err(f"{fam}: description_short exceeds 80 characters")
    if len(" ".join(str(pkg["description_full"]).split())) > 4000:
        rep.err(f"{fam}: description_full exceeds 4000 characters")

    for name, size in (("color.png", 192), ("outline.png", 32)):
        with Image.open(stage_dir / name) as im:
            if im.size != (size, size):
                rep.err(f"{fam}: {name} is {im.size}, expected {size}x{size}")
            if name == "outline.png":
                raw = im.convert("RGBA").tobytes()
                bad = sum(1 for i in range(0, len(raw), 4) if raw[i + 3] and raw[i:i + 3] != b"\xff\xff\xff")
                if bad:
                    rep.err(f"{fam}: outline.png has {bad} non-white opaque pixels")
                if not any(raw[i + 3] for i in range(0, len(raw), 4)):
                    rep.err(f"{fam}: outline.png is empty")
            else:
                rgb = im.convert("RGB")
                cols = {c for _, c in rgb.getcolors(1 << 16) or []}
                if any(abs(r - g) > 8 or abs(g - b) > 8 for r, g, b in cols):
                    rep.err(f"{fam}: color.png is not black and white")

    for s in skills:
        sdir = stage_dir / "skills" / s
        st = {"description_chars": 0, "body_chars": 0, "companion_files": 0, "bytes": 0}
        stats[s] = st
        if not NAME_RE.match(s) or len(s) > 64:
            rep.err(f"{s}: folder name is not kebab-case (<=64 chars)")
        if not (sdir / "SKILL.md").exists():
            rep.err(f"{s}: SKILL.md missing")
            continue
        fm, body, problem = parse_skill(sdir / "SKILL.md")
        if problem:
            rep.err(f"{s}: {problem}")
            continue
        if fm.get("name") != s:
            rep.err(f"{s}: frontmatter name '{fm.get('name')}' does not match folder")
        desc = fm.get("description") if isinstance(fm.get("description"), str) else ""
        if not desc.strip():
            rep.err(f"{s}: description missing")
        st["description_chars"], st["body_chars"] = len(desc), len(body)
        if len(desc) > MAX_DESC:
            rep.err(f"{s}: description is {len(desc)} chars (max {MAX_DESC})")
        if "Do NOT use" not in desc:
            rep.warn(f"{s}: description has no 'Do NOT use' guidance")
        for tok in sorted(set(SKILL_TOKEN_RE.findall(desc))):
            if tok not in known_ids:
                rep.err(f"{s}: description names unknown skill '{tok}'")
        if len(body) > MAX_BODY_CHARS:
            rep.err(f"{s}: body is {len(body)} chars (max {MAX_BODY_CHARS})")
        elif len(body) > WARN_BODY_CHARS:
            rep.warn(f"{s}: body is {len(body)} chars")
        for key in fm:
            if key not in {"name", "description", "license", "metadata", "compatibility", "allowed-tools"}:
                rep.warn(f"{s}: unexpected frontmatter key '{key}'")
        for ref in sorted(set(REF_RE.findall(body))):
            if not (sdir / "references" / ref).exists():
                rep.err(f"{s}: SKILL.md references missing file references/{ref}")
        if (sdir / "scripts").exists():
            rep.err(f"{s}: scripts/ is not allowed in a skill")
        files = [p for p in sdir.rglob("*") if p.is_file()]
        companions = [p for p in files if p != sdir / "SKILL.md"]
        st["companion_files"] = len(companions)
        if len(companions) > MAX_COMPANION_FILES:
            rep.err(f"{s}: {len(companions)} companion files (local max {MAX_COMPANION_FILES})")
        total = 0
        for p in files:
            rel = p.relative_to(sdir).as_posix()
            size = p.stat().st_size
            total += size
            if size > MAX_FILE_BYTES:
                rep.err(f"{s}: {rel} exceeds 5 MB")
            if not PATH_RE.match(rel) or ".." in rel:
                rep.err(f"{s}: path has disallowed characters: {rel}")
            for seg in rel.split("/"):
                if seg.startswith(".") or seg.split(".")[0].lower() in RESERVED:
                    rep.err(f"{s}: hidden or reserved path segment: {rel}")
            if p.suffix.lower() in {".exe", ".dll", ".ps1", ".py", ".bat", ".cmd", ".sh", ".js"}:
                rep.err(f"{s}: executable or script file not allowed: {rel}")
            if p.suffix.lower() in {".md", ".txt", ".yaml", ".yml", ".json", ".csv"}:
                if "\u2014" in p.read_text(encoding="utf-8"):
                    rep.warn(f"{s}: {rel} contains em dashes")
        st["bytes"] = total
        if total > MAX_SKILL_BYTES:
            rep.err(f"{s}: total size {total} bytes exceeds 10 MB")
    return stats


def validate_schema(fam: str, stage_dir: Path, rep: Report) -> str:
    schema = json.loads(SCHEMA_FILE.read_text(encoding="utf-8"))
    manifest = json.loads((stage_dir / "manifest.json").read_text(encoding="utf-8"))
    errs = sorted(Draft4Validator(schema).iter_errors(manifest), key=lambda e: list(e.path))
    for e in errs:
        rep.err(f"{fam}: schema: {'/'.join(str(x) for x in e.path) or '(root)'}: {e.message}")
    return "FAIL" if errs else "PASS"


def run_wiqd(stage_dir: Path, rep: Report, fam: str) -> str:
    exe = shutil.which("wiqd")
    if not exe:
        return "NOT RUN (wiqd not installed)"
    try:
        eula = subprocess.run([exe, "eula", "status"], capture_output=True, text=True, timeout=60)
        out = (eula.stdout + eula.stderr).lower()
        if "accept" not in out or "not" in out:
            return "NOT RUN (wiqd EULA not accepted)"
        res = subprocess.run([exe, "plugin", "validate", "--mode", "deep"], cwd=stage_dir,
                             capture_output=True, text=True, timeout=600)
    except Exception as e:  # noqa: BLE001
        return f"NOT RUN ({e})"
    if res.returncode:
        rep.err(f"{fam}: wiqd deep validation exit {res.returncode}")
    return f"exit {res.returncode}"


def make_zip(stage_dir: Path, zip_path: Path) -> int:
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    zip_path.unlink(missing_ok=True)
    files = sorted((p for p in stage_dir.rglob("*") if p.is_file() and p.name != "build-report.json"),
                   key=lambda p: p.relative_to(stage_dir).as_posix())
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        for p in files:
            info = zipfile.ZipInfo(p.relative_to(stage_dir).as_posix(), date_time=ZIP_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, p.read_bytes())
    return len(files)


# ------------------------------------------------------------ suite checks ---

def load_gold() -> dict[str, dict]:
    return gen_catalog.load_gold()


def label_only(patterns: list[str], role: dict) -> bool:
    vocab = set(re.findall(r"[a-z]+", (role["title"] + " " + role["id"]).lower())) | {"role", "template", "for", "the"}
    for p in patterns:
        stripped = re.sub(r"\(\?[a-z]+\)|\\[a-zA-Z]", " ", p)
        words = set(re.findall(r"[a-z]{2,}", stripped.lower()))
        if words - vocab or (not words and re.search(r"\d", stripped)):
            return False
    return bool(patterns)


def check_gold(skill: str, g: dict, rep: Report) -> None:
    fx = {f["id"]: f for f in g.get("fixtures", [])}
    asr = {a["id"]: a for a in g.get("assertions", [])}
    for label, items in (("fixture", g.get("fixtures", [])), ("assertion", g.get("assertions", []))):
        if len({item["id"] for item in items}) != len(items):
            rep.err(f"gold {skill}: duplicate {label} IDs")
    for f in fx.values():
        if not (ROOT / f["path"]).exists():
            rep.err(f"gold {skill}: fixture file missing {f['path']}")
    for a in asr.values():
        if a.get("kind") not in KINDS:
            rep.err(f"gold {skill}: {a['id']} has unknown kind {a.get('kind')}")
        if a.get("checker") not in CHECKERS:
            rep.err(f"gold {skill}: {a['id']} has unknown checker {a.get('checker')}")
        if a.get("checker") != "footer" and not a.get("patterns"):
            rep.err(f"gold {skill}: {a['id']} has no patterns")
        for p in a.get("patterns") or []:
            try:
                re.compile(p)
            except re.error as e:
                rep.err(f"gold {skill}: {a['id']} bad regex {p!r}: {e}")
        if not a.get("field"):
            rep.err(f"gold {skill}: {a['id']} has no output field")
        if a.get("fixture") and a["fixture"] not in fx:
            rep.err(f"gold {skill}: {a['id']} names unknown fixture {a['fixture']}")
        if a.get("kind") == "role" and not a.get("role_ids"):
            rep.err(f"gold {skill}: role assertion {a['id']} has no role_ids")
    scen = set()
    for c in g.get("cases", []):
        scen.add(c.get("scenario"))
        e = c.get("expect") or {}
        if e.get("outcome") not in OUTCOMES:
            rep.err(f"gold {skill}: case {c.get('case_id')} has invalid outcome {e.get('outcome')}")
        if e.get("outcome") == "HANDOFF" and not e.get("handoff_to"):
            rep.err(f"gold {skill}: case {c.get('case_id')} HANDOFF without handoff_to")
        for a in c.get("assertions") or []:
            if a not in asr:
                rep.err(f"gold {skill}: case {c.get('case_id')} names unknown assertion {a}")
        for f in c.get("fixtures") or []:
            if f not in fx:
                rep.err(f"gold {skill}: case {c.get('case_id')} names unknown fixture {f}")
        if c.get("scenario") in {"valid", "missing_conflicting"}:
            kinds = {asr[a]["checker"] for a in c.get("assertions") or [] if a in asr}
            if "footer" not in kinds:
                rep.err(f"gold {skill}: case {c.get('case_id')} lacks a footer assertion")
            if not any(asr[a]["kind"] == "structure" and asr[a]["checker"] != "footer"
                       for a in c.get("assertions", []) if a in asr):
                rep.err(f"gold {skill}: case {c.get('case_id')} lacks input-coverage evidence")
    for need in ("valid", "missing_conflicting", "out_of_scope"):
        if need not in scen:
            rep.err(f"gold {skill}: no {need} case (minimum is 3 scenarios)")


def suite_checks(scope_fams: list[str], staged: dict[str, Path], rep: Report,
                 selected: set[str] | None = None) -> dict:
    cat = yload(ROOT / "catalog.yaml")
    if selected is None:
        selected = gen_catalog.select_skills(cat, "pilot", scope_fams)
    fresh = gen_catalog.build_catalog()
    if cat != fresh:
        rep.err("catalog.yaml is stale relative to gold/templates - run python scripts/gen_catalog.py")
    skills = {s["id"]: s for s in cat["skills"]}
    if len(skills) != len(cat["skills"]):
        rep.err("catalog.yaml has duplicate skill IDs")
    # registry ownership: every source folder is cataloged in the family that holds it, and vice versa
    for fdir in sorted((ROOT / "plugins").iterdir()):
        sk = fdir / "skills"
        for s in sorted(p.name for p in sk.iterdir() if p.is_dir()) if sk.exists() else []:
            if s not in skills:
                rep.err(f"ownership: plugins/{fdir.name}/skills/{s} is not in catalog.yaml")
            elif skills[s]["family"] != fdir.name:
                rep.err(f"ownership: {s} is in plugins/{fdir.name} but catalog owns it in {skills[s]['family']}")
    for s in skills.values():
        exists = (ROOT / "plugins" / s["family"] / "skills" / s["id"] / "SKILL.md").exists()
        if s["id"] in selected and not exists:
            rep.err(f"ownership: {s['status']} skill {s['id']} has no source folder")
    # unique package IDs among non-placeholder plugin.yaml identities
    seen: dict[str, str] = {}
    for py in sorted((ROOT / "plugins").glob("*/plugin.yaml")):
        pid = str(yload(py)["package"]["id"])
        if pid.startswith("00000000"):
            continue
        if pid in seen:
            rep.err(f"package ID {pid} used by both {seen[pid]} and {py.parent.name}")
        seen[pid] = py.parent.name
    for fam, path in staged.items():
        expected = {s for s in selected if skills[s]["family"] == fam}
        actual = {p.name for p in (path / "skills").iterdir() if p.is_dir()}
        if actual != expected:
            rep.err(f"scope: {fam} staged skills differ from selection")
    gold = load_gold()
    for s in skills.values():
        if s["id"] in selected:
            if s["id"] not in gold:
                rep.err(f"gold: selected skill {s['id']} has no tests/gold/{s['id']}.yaml")
            else:
                if gold[s["id"]].get("family") != s["family"]:
                    rep.err(f"gold {s['id']}: family differs from catalog ownership")
                check_gold(s["id"], gold[s["id"]], rep)
    # role contract
    covered, uncovered = [], []
    for r in cat["roles"]:
        if r["primary_skill_id"] not in selected:
            uncovered.append(r["id"])
            continue
        if r["family_id"] not in scope_fams:
            continue
        rid, sk = r["id"], r["primary_skill_id"]
        ok = True
        def bad(msg: str) -> None:
            nonlocal ok
            ok = False
            rep.err(f"role {rid}: {msg}")
        s = skills.get(sk)
        if not s or s["family"] != r["family_id"] or sk not in selected:
            bad(f"primary skill {sk} is not a selected skill of {r['family_id']}")
        tpl = ROOT / (r.get("role_template_path") or "")
        if not r.get("role_template_path") or not tpl.is_file():
            bad(f"role template missing: {r.get('role_template_path')}")
        else:
            stg = staged.get(r["family_id"])
            rel = Path(r["role_template_path"]).relative_to(Path("plugins") / r["family_id"])
            if stg and not (stg / rel).is_file():
                bad("role template is not packaged with its skill")
            body = (ROOT / "plugins" / r["family_id"] / "skills" / sk / "SKILL.md").read_text(encoding="utf-8") \
                if s else ""
            if f"references/roles/{rid}.md" not in body:
                bad(f"{sk}/SKILL.md does not cite references/roles/{rid}.md")
        if not r.get("review_boundary") or r["review_boundary"] == "MISSING":
            bad("review_boundary missing (template needs a 'Reviewer role:' line)")
        g = gold.get(sk, {})
        fx = {f["id"] for f in g.get("fixtures", [])}
        asr = {a["id"]: a for a in g.get("assertions", [])}
        if not r.get("fixture_ids"):
            bad("no fixture_ids")
        for f in r.get("fixture_ids", []):
            if f not in fx:
                bad(f"fixture {f} not in gold")
        if not r.get("assertion_ids"):
            bad("no role assertion_ids")
        for a in r.get("assertion_ids", []):
            ad = asr.get(a)
            if not ad:
                bad(f"assertion {a} not in gold")
                continue
            if not ad.get("field") or ad.get("checker") not in CHECKERS or not ad.get("fixture"):
                bad(f"assertion {a} lacks field/checker/fixture")
            if label_only(ad.get("patterns") or [], r):
                bad(f"assertion {a} only restates the role label")
        cases = [c for c in g.get("cases", []) if rid in (c.get("role_ids") or [])]
        if not cases:
            bad("no evaluation case maps this role")
        for c in cases:
            if not any(asr.get(a, {}).get("kind") == "role" and rid in (asr[a].get("role_ids") or [])
                       for a in c.get("assertions") or []):
                bad(f"case {c['case_id']} has no role assertion for this role")
        (covered if ok else []).append(rid)
    return {"roles_validated": covered, "roles_not_yet_covered": uncovered,
            "roles_declared": [r["id"] for r in cat["roles"] if r["primary_skill_id"] in selected],
            "pilot_roles_declared": [r["id"] for r in cat["roles"] if r["pilot"]]}


# -------------------------------------------------------------------- main ---

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--plugin", action="append", default=[])
    ap.add_argument("--all", action="store_true", help="build the pilot families declared in catalog.yaml")
    ap.add_argument("--scope", choices=["pilot", "roadmap", "full"],
                    help="explicit skill selection; --all retains its pilot meaning")
    ap.add_argument("--profile", default="default")
    ap.add_argument("--no-zip", action="store_true")
    a = ap.parse_args()
    if a.all and a.scope:
        ap.error("use --all for the pilot, or --scope, not both")
    cat = yload(ROOT / "catalog.yaml")
    scope = a.scope or ("pilot" if a.all else "full")
    selected = gen_catalog.select_skills(cat, scope, a.plugin or None)
    fams = sorted({s["family"] for s in cat["skills"] if s["id"] in selected})
    if not (a.all or a.scope or a.plugin):
        fams = []
    if not fams:
        ap.error("give --plugin <family>, --scope or --all with a nonempty selection")
    unknown = set(a.plugin) - {f["id"] for f in cat["families"]}
    if unknown:
        ap.error(f"unknown families: {sorted(unknown)}")
    missing = [s["id"] for s in cat["skills"] if s["id"] in selected
               and not (ROOT / "plugins" / s["family"] / "skills" / s["id"] / "SKILL.md").is_file()]
    if missing:
        ap.error(f"selected skills missing: {missing}")
    for f in fams:
        if not (ROOT / "plugins" / f / "skills").exists():
            sys.exit(f"family '{f}' has no skills (status: {yload(ROOT / 'plugins' / f / 'plugin.yaml').get('status')})")
    deploy = a.profile != "default"
    rep = Report()
    known = {s["id"] for s in cat["skills"]}
    results, staged = {}, {}
    for fam in fams:
        plugin, firm, pkg = load_family(fam, a.profile)
        sd = ROOT / "build" / a.profile / fam
        skills = stage(fam, a.profile, plugin, firm, pkg, sd,
                       {s["id"] for s in cat["skills"] if s["id"] in selected and s["family"] == fam})
        staged[fam] = sd
        stats = lint_package(fam, sd, skills, firm, pkg, deploy, known, rep)
        schema = validate_schema(fam, sd, rep)
        wiqd = run_wiqd(sd, rep, fam)
        results[fam] = {"package_id": str(pkg["id"]), "version": str(pkg["version"]), "zip_name": pkg["zip_name"],
                        "skills": skills, "schema": f"v{SCHEMA_VERSION} {schema}", "wiqd": wiqd, "stats": stats,
                        "staged": sd.relative_to(ROOT).as_posix(), "content_sha256": gen_catalog.tree_hash(sd)}
        print(f"[{fam}] {len(skills)} skills, id {pkg['id']} v{pkg['version']}, schema {schema}, wiqd {wiqd}")
        for s, st in stats.items():
            print(f"    {s:40} desc {st['description_chars']:>4}  body {st['body_chars']:>6}  files {st['companion_files']:>2}")
    roles = suite_checks(fams, staged, rep, selected)
    print(f"[roles] validated {len(roles['roles_validated'])}/{len(roles['roles_declared'])} declared selected roles; "
          f"{len(roles['roles_not_yet_covered'])} roles not yet covered (not claimed)")
    rep.notes.append("Ten-package topology is NOT validated: an early ten-plugin routing test scored 80.6%, below "
                     "target. Deploy only the plugins each team needs. See docs/status.md.")
    for w in rep.warnings:
        print(f"  WARN  {w}")
    for n in rep.notes:
        print(f"  NOTE  {n}")
    for e in rep.errors:
        print(f"  ERROR {e}")
    if not rep.errors and not a.no_zip:
        for fam, r in results.items():
            zp = ROOT / "dist" / a.profile / f"{r['zip_name']}.zip"
            n = make_zip(staged[fam], zp)
            r["zip"] = zp.relative_to(ROOT).as_posix()
            r["zip_sha256"] = sha256(zp)
            r["zip_files"] = n
            print(f"  ZIP   {r['zip']} ({n} files, sha256 {r['zip_sha256'][:12]})")
    report = {"profile": a.profile, "scope": scope, "selected_skills": sorted(selected),
              "families": results, "roles": roles, "errors": rep.errors,
              "warnings": rep.warnings, "notes": rep.notes, "catalog_sha256": sha256(ROOT / "catalog.yaml")}
    rp = ROOT / "build" / a.profile / "build-report.json"
    rp.parent.mkdir(parents=True, exist_ok=True)
    rp.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    if rep.errors:
        print(f"BUILD FAILED: {len(rep.errors)} error(s)")
        return 1
    print(f"BUILD OK ({len(rep.warnings)} warning(s))")
    return 0


if __name__ == "__main__":
    sys.exit(main())
