# Contributing

Thanks for helping. Useful contributions include:

- **Output reports.** A prompt that gave a wrong, unsafe or unhelpful result. Use the issue form and attach synthetic inputs only.
- **Test cases.** New fixtures and gold files that catch a mistake a skill makes today.
- **Skill fixes.** Clearer triggers, tighter boundaries or better output structure.
- **New skills.** Start with an issue describing the recurring task, who does it and what the skill must never do, so we can agree on scope before you write it.

## Ground rules

- **Synthetic data only.** Never commit real project documents, client names, personal data, credentials or tenant identifiers. Make up the project, the firm and the people.
- **No copyrighted standards.** Cite a standard by name, edition and clause. Don't paste its text. Summaries in your own words are fine.
- **Drafts, never decisions.** Every skill produces a draft for a named professional role to review. A skill must never approve, certify, seal, size, rate or take an external action.
- **One task per skill.** If a request belongs to another skill, the skill should say which one and stop.

## Set up

```powershell
git clone https://github.com/EverythingIsChr0me/aec-cowork-plugins.git
cd aec-cowork-plugins
python -m pip install -r requirements.txt
```

Python 3.11 or later. PowerShell is optional; every command also runs as plain `python`.

## Change or add a skill

1. Read the [authoring contract](docs/authoring-contract.md). The build enforces most of it.
2. Edit or add `plugins/<family>/skills/<skill>/SKILL.md` and any files under its `references/` folder.
3. Add or update the synthetic inputs in `tests/fixtures/<skill>/` and the expected findings in `tests/gold/<skill>.yaml`. Cover a valid case, a missing or conflicting input and an out-of-scope request.
4. If you add a role template, put it under the skill's `references/roles/`.
5. Regenerate the derived files:

   ```powershell
   python scripts/gen_catalog.py
   python scripts/eval.py compile
   ```

6. Run the checks below and commit the regenerated `catalog.yaml` and `tests/cases.jsonl` with your change.

## Checks

These run on every pull request, and they must pass:

```powershell
python -B -m unittest discover -s tests -p "test_*.py"
python scripts/build.py --scope full --profile default --no-zip
python scripts/eval.py compile
```

The default profile prints one warning for each placeholder publisher field and app ID. That's expected. Errors are not.

A passing build only shows that a skill is well-formed. If your change affects behavior, say in the pull request how you tested it in Cowork, if you did, and what you saw.

## Pull requests

- Keep each pull request to one skill or one concern.
- Describe the problem, the change and the evidence.
- By contributing, you agree that your contribution is licensed under the [MIT License](LICENSE).

## Conduct

Everyone taking part is expected to follow the [Code of Conduct](CODE_OF_CONDUCT.md).
