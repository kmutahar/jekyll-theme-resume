# Sass reference (`_sass/`)

*Audience: theme developers*

Reference for the theme's styling system in [`_sass/`](../../_sass) and the entrypoint stylesheets in [`assets/css/`](../../assets/css): Dart Sass module architecture, partial inventory, and the dark mode tokens.

---

## Entrypoints & Compilation Architecture

### Stylesheet Entrypoints

Jekyll compiles files in [`assets/css/`](../../assets/css) that start with YAML front matter into final static CSS assets:

| Source SCSS | Compiled Output CSS | Consuming Layouts |
|---|---|---|
| [`assets/css/cv-ltr.scss`](../../assets/css/cv-ltr.scss) | `assets/css/cv-ltr.css` | [`_layouts/resume.html`](../../_layouts/resume.html) for every locale with `direction: ltr` |
| [`assets/css/cv-rtl.scss`](../../assets/css/cv-rtl.scss) | `assets/css/cv-rtl.css` | [`_layouts/resume.html`](../../_layouts/resume.html) for every locale with `direction: rtl` |
| [`assets/css/profile.scss`](../../assets/css/profile.scss) | `assets/css/profile.css` | [`_layouts/profile.html`](../../_layouts/profile.html) |
| [`assets/css/main.scss`](../../assets/css/main.scss) | `assets/css/main.css` | [`_layouts/default.html`](../../_layouts/default.html), [`_layouts/error.html`](../../_layouts/error.html) |

### Modern Dart Sass `@use` Architecture

The theme uses `@use` exclusively. The reasons are in [Why `@use` instead of `@import`](../explanation/architecture.md#why-use-instead-of-import).

### Overriding Partials in a Consuming Site

Steps: [Override Sass partials](../how-to/override-sass-partials.md).

---

## SCSS Partial Inventory

### 1. `_variables.scss`

- **File:** [`_sass/_variables.scss`](../../_sass/_variables.scss)
- **Role:** Font stacks and default sizes. Only `$white` and `$text_color` are read (by `_base.scss`, as fallbacks for `--bg-color` and `--text-color`); the other variables are currently unused.
- **Variables:**
  - `$black`: declared but not used.
  - `$white`, `$text_color`: color fallbacks. They are not declared with `!default`, so they cannot be configured with `@use ... with`.
  - `$container-width: 980px !default;`, `$grid-gutter: 10px !default;`, `$body-font`, `$mono-font`, `$body-font-size: 13px !default;`: declared but not used by any partial or entrypoint.

---

### 2. `_mixins.scss`

- **File:** [`_sass/_mixins.scss`](../../_sass/_mixins.scss)
- **Role:** Breakpoint helpers, typography mixins, and border accents.
- **Key Mixins:**
  - `@mixin media_mobile` (`max-width: 600px`)
  - `@mixin media_larger_than_mobile` (`min-width: 600px`)
  - `@mixin media_max($width)`, `@mixin media_min($width)`
  - `@mixin sans`, `sans_light`, `sans_regular`, `sans_bold`, `sans_extrabold`
  - `@mixin serif`, `serif_regular`, `serif_bold`
  - `@mixin section_border`, `section_border_thin` (print)
  - `@mixin clearfix`
  - `@mixin cv-button-base`: shared skin of `.contact-button` and `.cv-button`

---

### 3. `_normalize.scss`

- **File:** [`_sass/_normalize.scss`](../../_sass/_normalize.scss)
- **Role:** Normalize.css v8.0.1 browser baseline reset.

---

### 4. `_base.scss`

- **File:** [`_sass/_base.scss`](../../_sass/_base.scss)
- **Role:** HTML and body defaults, box-sizing, and screen-reader accessibility classes.
- **Key Features:**
  - Universal `box-sizing: border-box`.
  - `.sr-only` utility class for WCAG screen-reader announcements.
  - Selection background and text styling.

---

### 5. `_layout.scss`

- **File:** [`_sass/_layout.scss`](../../_sass/_layout.scss)
- **Role:** Floating language switcher component (`.language-switcher`, fixed top-left, hidden in print). The former grid classes (`.container`, `.columns`, `.one-third`, and so on) were removed.

---

### 6. `_resume-ltr.scss`

- **File:** [`_sass/_resume-ltr.scss`](../../_sass/_resume-ltr.scss)
- **Role:** The main resume stylesheet: every shared rule plus LTR positioning. Both entrypoints load it; `cv-rtl.scss` then layers `_resume-rtl.scss` on top.
- **Typography:** resume text reads `var(--font-locale, <default stack>)` and `var(--line-height-locale, <default>)`, so each locale's font and line height apply without per-language rules.
- **Components Styled:**
  - Header: Avatar (`.avatar`), candidate name, contact info row, and social links bar.
  - Contact CTA button (`.contact-button`) and "not looking" modifier.
  - Section headers (`.section-header`) and item cards (`.resume-item`).
  - Two-column responsive Languages table.
  - Print-specific media overrides (`@media print`).

---

### 7. `_resume-rtl.scss`

- **File:** [`_sass/_resume-rtl.scss`](../../_sass/_resume-rtl.scss)
- **Role:** Language-neutral RTL overrides scoped under `html[dir="rtl"]`, loaded last by `cv-rtl.scss`. Serves Arabic, Urdu, and any future RTL locale.
- **Key Overrides:**
  - Right-aligns section content, floats the job title right and the social links left, and flips the social icon margins.
  - Moves list indentation to the right and sets the languages table to `rtl`.
  - Resets `letter-spacing` to `normal` on headings.
  - Sets no `font-family` or `line-height`; those come from the locale CSS variables.

---

<a id="8-_profile-pagescss"></a>
<a id="8-_profile-page-scss"></a>
### 8. `_profile-page.scss`

- **File:** [`_sass/_profile-page.scss`](../../_sass/_profile-page.scss)
- **Role:** Styles for the dedicated portfolio landing page layout ([`_layouts/profile.html`](../../_layouts/profile.html)) and entrypoint [`assets/css/profile.scss`](../../assets/css/profile.scss).
- **Architecture:** Provides unconstrained vertical centering, avatar, bio typography, and CV action button without duplicating universal footer or SVG icon styles (which are loaded from [`_all-pages.scss`](../../_sass/_all-pages.scss)).

---

### 9. `_all-pages.scss`

- **File:** [`_sass/_all-pages.scss`](../../_sass/_all-pages.scss)
- **Role:** Universal styles shared across all layouts.
- **Key Features:**
  - Shared icon-link sizing, hover animations, and `.page-footer` spacing. Shared rules live here and `.sr-only` lives in `_base.scss`.
  - Complete dark-mode-aware typography rules for markdown content in `.main-content` (headings, paragraphs, blockquotes, tables, lists, and code blocks).
  - Header contact icons (`.header-contact-info`) and the error-page styles (`.error-page`).

---

### 10. `_dark-mode.scss`

- **File:** [`_sass/_dark-mode.scss`](../../_sass/_dark-mode.scss)
- **Role:** Single source of truth for all color tokens, theme overrides, and the floating toggle button.

---

## The Dark Mode Token System

### Design Tokens Table

Shared color styles use CSS custom properties defined on `:root` in [`_sass/_dark-mode.scss`](../../_sass/_dark-mode.scss):

| CSS Custom Property | Light Mode Value | Dark Mode Value | Semantic Role |
|---|---|---|---|
| **Background & Typography** | | | |
| `--bg-color` | `#ffffff` | `#121212` | Main page and viewport background |
| `--text-color` | `#333` | `#e0e0e0` | Primary reading and heading typography |
| `--text-muted` | `#999` | `#888888` | Secondary copy, timestamps, and details |
| `--text-light` | `#646464` | `#aaaaaa` | Tertiary descriptive text |
| `--border-color` | `#c7c7c7` | `#333333` | Section dividers and card borders |
| `--card-bg` | `#efefef` | `#1e1e1e` | Blockquote, code block and table header backgrounds |
| **Links & Navigation** | | | |
| `--link-color` | `#333` | `#e0e0e0` | Resume and footer links (`.main-content` links use `--accent-color`) |
| `--link-hover` | `#9c9c9c` | `#ffffff` | Hyperlink hover color |
| `--link-hover-color` | `var(--link-hover)` | `var(--link-hover)` | Resume item link hover |
| **Accent & Brand** | | | |
| `--accent-color` | `#3064a9` | `#6ba4e8` | Primary accents and focus outlines |
| `--accent-contrast-text` | `#ffffff` | `#121212` | Text and focus outline against the accent background |
| `--accent-hover` | `#307EA9` | `#8cbcf3` | Accent hover state |
| `--accent-hover-color` | `var(--accent-hover)` | `var(--accent-hover)` | `.main-content` link hover |
| `--social-hover-color` | `var(--accent-hover)` | `var(--accent-hover)` | Icon link hover text color (icon fill uses `--icon-hover-fill`) |
| `--about-color` | `var(--text-light)` | `var(--text-light)` | Profile page `.about` text |
| **Footer** | | | |
| `--footer-text-color` | `var(--text-muted)` | `var(--text-muted)` | Footer text |
| `--footer-link-color` | `var(--link-color)` | `var(--link-color)` | Footer links |
| **Icons & Graphics** | | | |
| `--icon-fill` | `#333` | `#e0e0e0` | No visible effect: its only rule targets `.icon`, which no shipped icon has |
| `--icon-fill-muted` | `#555555` | `#888888` | Social icon fill |
| `--icon-fill-dark` | `#000` | `#ffffff` | Base for `--header-icon-fill` and `--icon-hover-fill` |
| `--icon-hover-fill` | `var(--icon-fill-dark)` | `var(--icon-fill-dark)` | Icon hover fill |
| `--header-icon-fill` | `var(--icon-fill-dark)` | `var(--icon-fill-dark)` | Header contact icon fill |
| **Buttons (.contact-button, .cv-button)** | | | |
| `--button-bg` | `#efefef` | `#2a2a2a` | Action button background |
| `--button-text` | `#333` | `#e0e0e0` | Action button label color |
| `--button-hover-bg` | `#333` | `#444444` | Action button hover background |
| `--button-hover-text` | `#fff` | `#ffffff` | Action button hover label color |
| **Text Selection** | | | |
| `--selection-bg` | `rgba(51, 51, 51, .8)` | `rgba(107, 164, 232, .5)` | Highlighted text background |
| `--selection-color` | `#fff` | `#ffffff` | Highlighted text color |
| **Dark Mode Toggle Component** | | | |
| `--toggle-btn-border` | `var(--border-color)` | `var(--border-color)` | Toggle button border |
| `--toggle-btn-color` | `var(--text-color)` | `var(--text-color)` | Toggle button icon color |
| `--toggle-btn-hover-bg` | `var(--button-bg)` | `var(--button-bg)` | Toggle button hover background |
| `--toggle-btn-focus-ring`| `var(--accent-color)`| `var(--accent-color)`| Toggle button focus ring outline |

### Two-Tier Activation Mechanism

Why activation has two tiers: [Dark mode approach](../explanation/dark-mode-approach.md#two-tiers-of-activation).

1. **Automatic Detection:**
   ```scss
   @media (prefers-color-scheme: dark) {
     :root:not([data-color-scheme="light"]):not([data-theme="light"]) {
       --bg-color: #121212;
       --text-color: #e0e0e0;
       // ...
     }
   }
   ```
2. **Explicit User Pin:**
   ```scss
   :root[data-color-scheme="dark"],
   :root[data-theme="dark"] {
     --bg-color: #121212;
     --text-color: #e0e0e0;
     // ...
   }
   ```

The same blocks also match `[data-color-scheme="dark"]`, `[data-theme="dark"]` and `html.dark` on any element. To override a dark system preference, set `data-theme="light"` or `data-color-scheme="light"` on `<html>`. `class="light"` does not override it.

### Print Media Resets

When printing to physical paper or PDF, [`_sass/_dark-mode.scss`](../../_sass/_dark-mode.scss) enforces a strict print reset:

```scss
@media print {
  :root,
  :root[data-color-scheme="dark"],
  :root[data-color-scheme="light"],
  :root[data-theme="dark"],
  :root[data-theme="light"],
  [data-color-scheme="dark"],
  [data-theme="dark"],
  html.dark,
  html.light {
    color-scheme: light !important;
    --bg-color: #ffffff !important;
    --text-color: #000000 !important;
    --border-color: #c7c7c7 !important;
    --card-bg: #fff !important;
    /* ...the other text, link, accent, icon, button and selection tokens follow */
  }
  html,
  body {
    background-color: #fff !important;
    color: #000 !important;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }
  .dark-mode-toggle,
  #dark-mode-toggle {
    display: none !important;
  }
}
```

The block resets the color tokens to black, white, or grey values (`--selection-bg` becomes `transparent`; `--accent-contrast-text` is not reset), whichever scheme the page is pinned to, forces `html` and `body` to `#fff` and `#000`, and hides the toggle.

---

## WCAG 2.2 Accessibility & High-Contrast Standards

- **Contrast:** see [Accessibility decisions](../explanation/accessibility-decisions.md) for the pair-based contrast rule; [accessibility-coverage.md](accessibility-coverage.md) lists current limitations and verification steps.
- **Focus Rings:** Interactive elements have visible focus outlines:
  ```scss
  :focus-visible {
    outline: 2px solid var(--accent-color, #3064a9);
    outline-offset: 2px;
  }
  ```
- **Screen-Reader Utility:**
  ```scss
  .sr-only {
    position: absolute;
    width: 1px;
    height: 1px;
    padding: 0;
    margin: -1px;
    overflow: hidden;
    clip: rect(0, 0, 0, 0);
    white-space: nowrap;
    border-width: 0;
    text-decoration: none !important;
  }
  ```

---

## Locale Typography & RTL Mechanics

- **Per-locale typography:** `_layouts/resume.html` emits `--font-locale` (from the locale's `font_family`, when non-empty) and `--line-height-locale` (from `line_height`) in an inline `:root` style, and `_sass/_resume-ltr.scss` reads both with the theme defaults as fallbacks. Shipped font and line-height values: [locale-keys.md](locale-keys.md#shipped-locales). To change a language's font, see [Override locale strings](../how-to/override-locale-strings.md#change-a-languages-font).
- **Direction selects the entrypoint:** the layout links `cv-<direction>.css` (see the entrypoints table).
- **RTL scope:** overrides activate via `html[dir="rtl"]`; rationale in [Multilingual and RTL design](../explanation/multilingual-and-rtl-design.md#typography--rtl).
