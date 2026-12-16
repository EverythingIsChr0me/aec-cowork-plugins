# Building and testing the packages

This page is for the people who maintain the skills. Business users can skip it.

The skills are plain Markdown files under `plugins\<family>\skills\<skill>\SKILL.md`. A build script checks them, adds your firm profile to every skill and, when asked, packages one ZIP per plugin for upload to the Microsoft 365 admin center.

> [!NOTE]
> Code comments refer to an internal design specification (`PLAN.md`). It is not part of this repository.

## Requirements

- Python 3.11 or later (CI uses 3.12)
- `pip install -r requirements.txt`
- PowerShell 7 or later, only if you want the `build.ps1` wrapper. Every command below also works with `python` on Windows, macOS or Linux.

## Validate everything without packaging

```powershell
python scripts/build.py --scope full --profile default --no-zip     # all ten plugins, 46 skills
python scripts/build.py --all --profile default --no-zip            # the four pilot plugins only
python scripts/build.py --scope roadmap --profile default --no-zip  # the 17 prototypes only
python scripts/build.py --plugin civil --profile default --no-zip   # one plugin
python scripts/eval.py compile                                      # check the test cases and gold files
python -B -m unittest discover -s tests -p "test_*.py"              # unit tests
python scripts/build_site.py                                        # the public site, into build/site
```

`--profile default` uses the neutral firm profile in `config/firm-profile.yaml`. It is for validation only. The build prints one warning for each placeholder publisher field and app ID, about 50 in a full build. These warnings are expected, and the build still ends with `BUILD OK`. A deployment profile turns them into errors.

The same checks run on every pull request. See `.github/workflows/ci.yml`.

## Build installable packages for your firm

1. Copy `config\firm-profile.yaml` and tailor it. See [Tailor the plugins to your firm](admin-setup.md#tailor-the-plugins-to-your-firm).
2. Copy `config/profiles/example.yaml` to `config/profiles/<firm>.yaml` and `example.civil.yaml` to `<firm>.civil.yaml`. Give every plugin a new app ID and your real publisher name, website, privacy and terms URLs. The comments in the example explain each field.
3. Build:

   ```powershell
   python scripts/build.py --all --profile <firm>              # pilot plugins
   python scripts/build.py --plugin civil --profile <firm>
   python scripts/build.py --scope full --profile <firm>       # all ten, including prototypes
   ```

   On Windows you can use the wrapper instead: `pwsh -File scripts\build.ps1 -All -Profile <firm>`.

   ZIPs are written to `dist\<firm>\`. A deployment profile fails the build if any identity field is still a placeholder.

Regenerate the catalog after changing skills, gold files or role templates:

```powershell
python scripts\gen_catalog.py
```

## Evaluate in Cowork

```powershell
python scripts\eval.py compile
python scripts\eval.py prepare --scope pilot --profile <firm> --repeats 3
python scripts\eval.py score --run-dir tests\runs\<run-id>
```

`prepare` reads `build\<firm>\build-report.json` and writes an operator packet for live Cowork runs. `score` reports any missing output or grade as NOT RUN, never as passed.

## Layout

| Path | Contents |
| --- | --- |
| `plugins\<family>\` | `plugin.yaml` (package identity) and `skills\<skill>\` |
| `shared\references\` | Reference files added to every non-Civil skill |
| `config\` | Firm profiles and deployment profiles |
| `tests\` | Synthetic fixtures, gold files and routing cases |
| `samples\legacy\` | Sample inputs from the earlier AEC and Civil packages |
| `examples\` | Worked examples for business users |
| `assets\` | Plugin icons and documentation screenshots |
| `tools\schema\` | Microsoft 365 app manifest schema used by the build |
| `tests\experiments\` | Comparative evaluation tasks for the two held candidates |
| `.github\` | CI workflow, issue and pull request templates |
