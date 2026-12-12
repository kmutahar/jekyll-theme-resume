# jekyll-theme-resume logo

The logo for [jekyll-theme-resume](../README.md): vector files, web icons and the source that builds them, for the project website, the README and social pages. The mark is one folded ribbon writing "cv" with a rising end. It does not replace the favicons of sites built with the theme.

## Use it

Take an SVG from [`logo/`](logo/) or [`web/`](web/):

| Use | File |
|---|---|
| Site header, README, docs | [`logo/horizontal-color.svg`](logo/horizontal-color.svg) (light), [`logo/horizontal-on-dark.svg`](logo/horizontal-on-dark.svg) (dark) |
| Narrow or square spaces | [`logo/stacked-color.svg`](logo/stacked-color.svg), [`logo/stacked-on-dark.svg`](logo/stacked-on-dark.svg) |
| Mark alone, 64 px and up | [`logo/symbol-color.svg`](logo/symbol-color.svg), [`logo/symbol-on-dark.svg`](logo/symbol-on-dark.svg) |
| Mark alone, under 64 px | [`logo/symbol-small.svg`](logo/symbol-small.svg) |
| One-colour printing | `logo/*-black.svg`, `logo/*-white.svg` |
| Browser tab | [`web/favicon.svg`](web/favicon.svg), `web/favicon.ico` (generated) |
| App icon | [`web/app-icon.svg`](web/app-icon.svg); the PNG icons in `web/` are generated |
| Web wiring (assumes icons at the site root) | [`web/site.webmanifest`](web/site.webmanifest), [`web/head-snippet.html`](web/head-snippet.html) |

Files marked "generated" are not stored in git. [`source/make.sh`](source/make.sh) creates them.

## Layout

| Path | Contents |
|---|---|
| [`logo/`](logo/) | The logo in every colour version and layout (SVG) |
| [`web/`](web/) | Favicon, app icon, web manifest and head tags |
| [`source/`](source/) | [`ribbon.py`](source/ribbon.py) (shape), [`build.py`](source/build.py) (colours and layouts), the font, the render scripts and [`make.sh`](source/make.sh) |

The SVGs in `logo/` and `web/` are generated. Change the logo in `source/` and rebuild; do not edit them by hand.

## Colours

| Name | HEX | RGB | Used for |
|---|---|---|---|
| Ribbon blue | `#2563EB` | 37, 99, 235 | Ribbon, icon tile |
| Fold blue | `#163A8A` | 22, 58, 138 | Folds on light |
| Light blue | `#60A5FA` | 96, 165, 250 | Ribbon on dark |
| Ink | `#0F172A` | 15, 23, 42 | Lettering on light |

No CMYK or Pantone values: choose them with a printer's proof if the logo is ever printed.

## Rules

- **Clear space:** at least the width of the ribbon's rising tip on every side.
- **Minimum size:** full-colour mark 64 px; horizontal lockup 160 px wide. At 16 px even the small mark is faint.
- **Do not:** stretch, rotate, recolour, add shadows or gradients, or retype the name in another font.

## Rebuild

```bash
source/make.sh
```

It rewrites `logo/` and `web/` in place, so hand edits to those folders are lost.

Needs:

- Linux or macOS with `bash` and Python 3.9 or newer.
- Google Chrome. `source/render/render_png.py` also supports other renderers; run it with `--which` to list them.
- Network access on the first run, which installs `skia-pathops` and `fonttools` into `source/.venv` (git ignores it).

## Limits

- No trademark search has been done.
- Lettering is Noto Sans Bold, converted to outlines, with no kerning.

## Licences

- Font: Noto Sans, SIL Open Font License 1.1 ([`source/font/LICENSE`](source/font/LICENSE)).
- Render scripts: copied from the logo-design skill, MIT ([`source/render/LICENSE`](source/render/LICENSE)).
