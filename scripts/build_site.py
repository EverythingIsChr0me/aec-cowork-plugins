"""Build the GitHub Pages site into build/site.

    python scripts/build_site.py

The page template, styles and script live in site/, with the business value statements in
site/value.yaml. Everything else the page says about plugins, skills, roles and prompts is read
from catalog.yaml, README.md, docs/ and examples/, so the site can't disagree with them. The build fails if a source it needs is missing or renamed.
"""
from __future__ import annotations

import html
import json
import re
import shutil
import sys
import zipfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
REPO_URL = "https://github.com/EverythingIsChr0me/aec-cowork-plugins"
SITE_URL = "https://everythingischr0me.github.io/aec-cowork-plugins"

STATUS = {"pilot": "Pilot", "carry-forward": "Earlier release", "prototype": "Prototype"}
MAIN = ["construction-controls", "project-delivery", "design-production", "building-systems", "civil"]
PROTOTYPES = ["structural", "geotechnical", "environmental", "architecture", "planning-geospatial"]
WALKTHROUGH = "estimate-review"
WALKTHROUGH_FILES = [
    ("estimate-revA-revB.csv", "Both estimate revisions, line by line"),
    ("basis-of-estimate-revB.md", "Assumptions, allowances, escalation and contingency"),
    ("quote-q-echo-311.txt", "A metal deck quote, priced in different units"),
    ("budget-actuals-2026-10.csv", "The October budget report"),
]

esc = html.escape


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def inline(md: str) -> str:
    """Escape Markdown text and keep only bold, emphasis and code. Links keep their text."""
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", md.strip())
    text = esc(text, quote=False)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    return re.sub(r"\*([^*]+)\*", r"<em>\1</em>", text)


def section(md: str, heading: str) -> str:
    m = re.search(rf"^## {re.escape(heading)}[^\n]*\n(.*?)(?=^## |\Z)", md, re.M | re.S)
    if not m:
        sys.exit(f"build_site: section '## {heading}' not found")
    return m.group(1)


def bullets(md: str) -> list[str]:
    return [m.strip() for m in re.findall(r"^- (?:\[ \] )?(.+)$", md, re.M)]


def skill_table(md: str) -> dict[str, dict]:
    """Rows of the 'Skill | Use it to | Try saying' tables, keyed by skill ID."""
    rows = {}
    for name, sid, use, say in re.findall(
        r"^\| (.+?) \(`([a-z0-9-]+)`\) \| (.+?) \| \*(.+?)\* \|$", md, re.M
    ):
        rows[sid] = {"name": name, "use": use, "say": say}
    return rows


def full_prompts() -> dict[str, str]:
    """The first prompt in docs/prompts.md whose attachments all sit in one fixture folder."""
    folders = {d.name: {f.name for f in d.iterdir()} for d in (ROOT / "tests/fixtures").iterdir() if d.is_dir()}
    out: dict[str, str] = {}
    for prompt in re.findall(r"^\*\*[^\n]+\n> ([^\n]+)$", read("docs/prompts.md"), re.M):
        files = set(re.findall(r"[\w-]+\.(?:md|csv|txt)", prompt))
        for sid, names in folders.items():
            if files and files <= names:
                out.setdefault(sid, prompt)
    return out


def load() -> dict:
    catalog = yaml.safe_load(read("catalog.yaml"))
    skills = {s["id"]: s for s in catalog["skills"]}
    proto_md = read("docs/plugins/prototypes.md")
    readme = read("README.md")
    prompts = full_prompts()

    plugins, by_skill = [], {}
    for fid in MAIN + PROTOTYPES:
        fam = next(f for f in catalog["families"] if f["id"] == fid)
        name = fam["short_name"].removesuffix(" for Cowork")
        if fid in MAIN:
            md = read(f"docs/plugins/{fid}.md")
            rows = skill_table(section(md, "Skills"))
            intro = next(p for p in md.split("\n\n") if p.startswith("For "))
            wont, guide = bullets(section(md, "What it won't do")), f"docs/plugins/{fid}.md"
            if fid == "civil":
                rows |= skill_table(section(proto_md, "Civil Engineering"))
        else:
            rows = skill_table(section(proto_md, fam["short_name"]))
            m = re.search(rf"^\| \[{re.escape(name)}\]\([^)]+\) \| (.+?) \| \d+ \|$", readme, re.M)
            if not m:
                sys.exit(f"build_site: {name} is missing from the README prototype table")
            intro = f"Drafts {m.group(1)[0].lower()}{m.group(1)[1:]}."
            wont, guide = bullets(section(proto_md, "What they won't do")), "docs/plugins/prototypes.md"

        expected = {s for s in fam["skills"] if skills[s]["status"] in STATUS}
        if set(rows) != expected:
            sys.exit(f"build_site: {fid} docs and catalog.yaml disagree on skills: {sorted(set(rows) ^ expected)}")
        for sid, row in rows.items():
            samples = f"tests/fixtures/{sid}"
            if skills[sid]["status"] == "carry-forward":
                # These read the user's own Microsoft 365 data, so there is nothing to attach.
                own = sid in ("civil-project-dashboard", "civil-timesheet-tracker", "civil-pdf-markup-standards")
                samples = "" if own else "samples/legacy/civil"
            row |= {"id": sid, "status": STATUS[skills[sid]["status"]], "plugin": fid,
                    "prompt": prompts.get(sid, row["say"]), "samples": samples}
            by_skill[sid] = row
        plugins.append({"id": fid, "name": name, "intro": intro, "wont": wont, "guide": guide,
                        "main": fid in MAIN, "skills": list(rows.values())})

    roles = [{"id": r["id"], "title": r["title"], "plugin": r["family_id"], "skill": r["primary_skill_id"]}
             for r in catalog["roles"] if r["primary_skill_id"] in by_skill]
    value = yaml.safe_load(read("site/value.yaml"))
    missing = {r["skill"] for r in roles} - set(value["skills"]) | set(MAIN) ^ {t["plugin"] for t in value["teams"]}
    if missing:
        sys.exit(f"build_site: site/value.yaml has no entry for {sorted(missing)}")
    return {"plugins": plugins, "skills": by_skill, "roles": roles, "value": value}


def tag(status: str) -> str:
    return f'<span class="tag tag-{status.split()[0].lower()}">{status}</span>'


def blob(path: str) -> str:
    return f"{REPO_URL}/{'blob' if Path(path).suffix else 'tree'}/main/{path}"


def in_role(prompt: str, title: str) -> str:
    """Several roles share a starter prompt. Open it with the role the visitor picked."""
    role = title if title.split()[0].isupper() else title[0].lower() + title[1:]
    return re.sub(r"^(?:I'm the [\w ]+?|I coordinate BIM)(?= on | for | reviewing )", f"I'm the {role}", prompt)


def count(n: int) -> str:
    return f"{n} skill{'' if n == 1 else 's'}"


def render_teams(data: dict) -> str:
    return "\n".join(
        f'<li><div><h3>{esc(t["headline"])}</h3>'
        f'<p>{esc(t["who"])}</p></div>'
        f'<p><b>The problem</b>{esc(t["problem"])}</p>'
        f'<p><b>What you get</b>{esc(t["gain"])}</p>'
        f'<a href="#plugin-{t["plugin"]}">{esc(next(p["name"] for p in data["plugins"] if p["id"] == t["plugin"]))}</a></li>'
        for t in data["value"]["teams"]
    )


def render_role_options(data: dict) -> str:
    out = []
    for p in data["plugins"]:
        roles = [r for r in data["roles"] if r["plugin"] == p["id"]]
        options = "".join(f'<option value="{r["id"]}">{esc(r["title"])}</option>' for r in roles)
        out.append(f'<optgroup label="{esc(p["name"])}">{options}</optgroup>')
    return "\n".join(out)


def render_tabs(data: dict, main: bool) -> str:
    return "\n".join(
        f'<a class="plugin-tab" href="#plugin-{p["id"]}" data-plugin="{p["id"]}">'
        f'<span class="plugin-tab-name">{esc(p["name"])}</span>'
        f'<span class="plugin-tab-count">{count(len(p["skills"]))}</span></a>'
        for p in data["plugins"] if p["main"] == main
    )


def render_panels(data: dict) -> str:
    out = []
    for p in data["plugins"]:
        status = p["skills"][0]["status"]  # shown once in the header; rows show only exceptions
        rows = "\n".join(
            f'<tr id="skill-{s["id"]}"><th scope="row">{inline(s["name"])}'
            f'{"" if s["status"] == status else " " + tag(s["status"])}</th>'
            f'<td>{inline(s["use"])}</td><td class="say">{inline(s["say"])}</td></tr>'
            for s in p["skills"]
        )
        wont = "".join(f"<li>{inline(w)}</li>" for w in p["wont"])
        out.append(f"""<article class="plugin-panel" id="plugin-{p['id']}" data-plugin="{p['id']}">
<header class="plugin-head">
<img src="assets/icons/{p['id']}.png" width="52" height="52" alt="" loading="lazy">
<h3>{esc(p['name'])}</h3>
{tag(status)}
</header>
<p class="plugin-intro">{inline(p['intro'])}</p>
<table class="skill-table">
<thead><tr><th scope="col">Skill</th><th scope="col">Use it to</th><th scope="col">Try saying</th></tr></thead>
<tbody>
{rows}
</tbody>
</table>
<div class="plugin-foot">
<div><h4>What it won't do</h4><ul class="ruled">{wont}</ul></div>
<p><a href="{blob(p['guide'])}">Read the {esc(p['name'])} guide</a></p>
</div>
</article>""")
    return "\n".join(out)


def render_files() -> str:
    return "\n".join(
        f'<li><a href="samples/{name}" download>{name}</a><span>{esc(what)}</span></li>'
        for name, what in WALKTHROUGH_FILES
    )


def render_checks(md: str) -> str:
    checks = bullets(section(md, "What to look for"))
    return "\n".join(
        f'<li><label><input type="checkbox"><span>{inline(c)}</span></label></li>' for c in checks
    )


def render_examples() -> str:
    rows = re.findall(r"^\| \[(.+?)\]\((.+?)/README\.md\) \| (.+?) \| (.+?) \| .+? \|$", read("examples/README.md"), re.M)
    return "\n".join(
        f'<li><a href="{REPO_URL}/tree/main/examples/{folder}">{esc(name)}</a>'
        f"<span>{inline(shows)}</span><span class=\"meta\">{esc(plugin)}</span></li>"
        for name, folder, plugin, shows in rows if folder != WALKTHROUGH
    )


def walkthrough_prompt(md: str) -> str:
    return re.search(r"^> (.+)$", section(md, "Prompt"), re.M).group(1).strip()


def build(out: Path) -> None:
    data = load()
    example = read(f"examples/{WALKTHROUGH}/README.md")
    template = read("site/index.html")

    # The page splits the prompt into labelled parts. Joined back up, they must be the real one.
    parts = [html.unescape(p) for p in re.findall(r'data-prompt-part>(.*?)</dd>', template, re.S)]
    if " ".join(parts) != walkthrough_prompt(example):
        sys.exit(f"build_site: the walkthrough prompt no longer matches examples/{WALKTHROUGH}/README.md")

    names = {p["id"]: p["name"] for p in data["plugins"]}
    role_data = {
        r["id"]: {
            "skill": s["name"], "status": s["status"], "value": data["value"]["skills"][s["id"]], "use": re.sub(r"[`*]", "", s["use"]), "prompt": in_role(s["prompt"], r["title"]),
            "plugin": s["plugin"], "pluginName": names[s["plugin"]],
            "samples": blob(s["samples"]) if s["samples"] else "",
        }
        for r in data["roles"] for s in [data["skills"][r["skill"]]]
    }
    all_skills = list(data["skills"].values())
    prototypes = sum(s["status"] == "Prototype" for s in all_skills)
    values = {
        "repo": REPO_URL,
        "site": SITE_URL,
        "skill_count": str(len(all_skills)),
        "prototype_count": str(prototypes),
        "main_count": str(len(all_skills) - prototypes),
        "check_count": str(len(bullets(section(example, "What to look for")))),
        "teams": render_teams(data),
        "role_options": render_role_options(data),
        "role_data": json.dumps(role_data, ensure_ascii=False).replace("</", "<\\/"),
        "main_tabs": render_tabs(data, True),
        "prototype_tabs": render_tabs(data, False),
        "panels": render_panels(data),
        "files": render_files(),
        "checks": render_checks(example),
        "examples": render_examples(),
    }
    page = re.sub(r"\{\{(\w+)\}\}", lambda m: values[m.group(1)], template)

    if out.exists():
        shutil.rmtree(out)
    shutil.copytree(ROOT / "site", out, ignore=shutil.ignore_patterns("README.md", "value.yaml"))
    (out / "index.html").write_text(page, encoding="utf-8", newline="\n")
    (out / ".nojekyll").touch()

    (out / "assets/icons").mkdir(parents=True)
    for p in data["plugins"]:
        shutil.copy(ROOT / f"assets/icons/{p['id']}/color.png", out / f"assets/icons/{p['id']}.png")

    (out / "samples").mkdir()
    with zipfile.ZipFile(out / f"samples/{WALKTHROUGH}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for name, _ in WALKTHROUGH_FILES:
            src = ROOT / f"examples/{WALKTHROUGH}/{name}"
            shutil.copy(src, out / "samples" / name)
            z.writestr(zipfile.ZipInfo(name, (2026, 1, 1, 0, 0, 0)), src.read_bytes(), zipfile.ZIP_DEFLATED)

    size = sum(f.stat().st_size for f in out.rglob("*") if f.is_file())
    print(f"site built: {len(data['plugins'])} plugins, {len(all_skills)} skills, {len(data['roles'])} roles, "
          f"{size // 1024} KB in {out.relative_to(ROOT).as_posix()}")


if __name__ == "__main__":
    build(ROOT / "build" / "site")
