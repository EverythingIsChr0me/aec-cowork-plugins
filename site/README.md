# Site source

The public walkthrough, published with GitHub Pages. Build it with:

```powershell
python scripts/build_site.py
```

The result is written to `build/site`. To preview it, run `python -m http.server --directory build/site` and open http://localhost:8000.

| File | What it holds |
| --- | --- |
| `index.html` | Page text and structure, with `{{placeholders}}` that the build fills in |
| `value.yaml` | Business value for each team and for each skill a role starts with |
| `styles.css`, `app.js` | Design and behaviour. There are no dependencies. |
| `assets/` | Photos, screenshots and fonts |

Plugins, skills, roles, prompts and limits come from `catalog.yaml`, `README.md`, `docs/plugins`, `docs/prompts.md` and `examples`. Change them there, not here. The build stops if those sources disagree.

## Credits

- **Photos:** AI-generated illustrations. They don't show real projects.
- **Screenshots:** cropped from `assets/screenshots`.
- **Fonts:** [League Gothic](https://github.com/theleagueof/league-gothic), [Public Sans](https://github.com/uswds/public-sans) and [JetBrains Mono](https://github.com/JetBrains/JetBrainsMono), each under the [SIL Open Font License 1.1](https://openfontlicense.org). The font files carry their copyright and license notices.
