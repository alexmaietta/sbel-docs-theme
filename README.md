# sbel-docs-theme

Simulation Based Engineering Lab branding for MkDocs Material docs. It keeps a minimal Material look and adds the SBEL logo, favicons, a lab credit in the footer and links to the lab's other projects.

## Use it

Add the package to the docs requirements.

```
mkdocs-sbel @ git+https://github.com/alexmaietta/sbel-docs-theme@v0.1.0
```

Turn on the plugin with the Material theme.

```yaml
theme:
  name: material
  font:
    text: IBM Plex Sans
    code: IBM Plex Mono
  palette:
    - scheme: default
      primary: custom
      accent: custom
    - scheme: slate
      primary: custom
      accent: custom
plugins:
  - search
  - sbel
```

[example/mkdocs.yml](example/mkdocs.yml) has a complete config with the color scheme toggle and the recommended features.

## What it adds

- Header with the SBEL logo and the project name, linked to the docs home. Phones show the logo mark only.
- Footer credit with the SBEL logo linked to the lab site, a "developed at" line and the other lab projects.
- Lab social links appended to `extra.social`.
- Favicons (SVG, ICO, 32px PNG and an Apple touch icon) unless the project sets `theme.favicon`.
- `base.css`, the shared minimal restyle of Material, and `sbel.css`, the brand layer. Both load before the project's own `extra_css`, so project rules win.

Partials in a project's `custom_dir` still override the ones here.

## Lab data

[src/mkdocs_sbel/sbel.yml](src/mkdocs_sbel/sbel.yml) is the central list of lab details, social links and projects. Each site leaves itself out of "More from SBEL" by matching its `repo_url` or `site_url` against a project's `url`, `repo` or `docs`. To add a project, add it to `sbel.yml`, bump the version and tag a release.

A project can override any field under `extra.sbel` in its own `mkdocs.yml`.

## Options

| Option | Default | Meaning |
| --- | --- | --- |
| `base` | `true` | Load `base.css`. Set it to `false` to keep only the brand layer on top of stock Material |
| `more` | `true` | Show the other lab projects in the footer |
| `social` | `true` | Add the lab social links |

```yaml
plugins:
  - sbel:
      base: false
```

## Logo

[scripts/sbel_logo.py](scripts/sbel_logo.py) rebuilds every logo asset from geometry. The mark is four identical bars on one baseline, tilted 50°, 50°, 32.5° and 15°, with each bar's top corner resting on the next. The wordmark is squared lettering on a 100-unit cap grid. It needs Inkscape and ImageMagick for the PNG and ICO exports.

```
python scripts/sbel_logo.py src/mkdocs_sbel/templates/assets/sbel
mv src/mkdocs_sbel/templates/assets/sbel/sbel-logo.html src/mkdocs_sbel/templates/partials/
```

## Preview

```
pip install -e .
mkdocs serve -f example/mkdocs.yml
```
