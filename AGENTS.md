# AGENTS.md: Operating Manual for AI Agents

Single source of truth for every AI coding assistant working in this repository (Claude Code, Codex, Cursor, Copilot, Antigravity, Warp). [`CLAUDE.md`](CLAUDE.md) only points here.

**jekyll-theme-resume** is a Ruby gem / Jekyll theme for data-driven, multilingual resume and CV websites. One locale-agnostic layout renders every language, LTR or RTL, from per-language YAML data and locale files. Six locales ship: English (`en`), Arabic (`ar`), Spanish (`es`), French (`fr`), German (`de`), Urdu (`ur`).
- **RubyGems**: https://rubygems.org/gems/jekyll-theme-resume
- **Homepage**: https://jekyll-theme-resume.mutahar.me/
- **Demo**: https://jekyll-theme-resume.mutahar.me/demo/

## 1. Rules

### Rule 1: All-Locale Parity
Language differences live only in data. Every language renders through `_layouts/resume.html` and direction-based stylesheets.
- **Visible text** belongs in `_data/locales/<lang>.yml`. When adding or renaming a key, update all six locale files so the key sets stay identical.
- **Templates** read the active locale (`locale.ui.*`, `locale.direction`) and never branch on a language code.
- **RTL** changes go in `_sass/_resume-rtl.scss` as language-neutral overrides under `html[dir="rtl"]`.

### Rule 2: One Source for Agent Guidance
Keep all agent guidance in this file. `CLAUDE.md` stays a pointer.

### Rule 3: Issue-Driven Implementation
Planned features are [GitHub issues](https://github.com/kmutahar/jekyll-theme-resume/issues). Read the issue's implementation brief for target files, schemas and test criteria before starting. A settings key proposed in a brief does not exist until the feature ships.

### Rule 4: Historical Awareness
Before fixing a bug, a security finding or refactoring, read `git log` for prior fixes in the same area.

### Rule 5: Build & Packaging Verification
Run `bin/verify` before declaring a task complete. It runs the demo build (`jekyll build --source demo`), `bundle exec rake` (tests, RuboCop, data validation) and `gem build`, writes the full output to `/tmp/resume-theme-verify.log`, prints one PASS/FAIL line per step (plus the log tail on failure), and removes build artifacts. Run the steps individually only to debug a failure.

*Done* means 0 Liquid errors, 0 test failures, 0 RuboCop offenses, and a successful gem build.

### Rule 6: Gated Commits
Run verification and propose commit messages for the user's review. Run `git commit` only when the user explicitly says so.

### Rule 7: Clean Workspace
Before declaring a task complete or proposing commits, remove the scratch files, test outputs and build caches (`.jekyll-cache`, `_site`) you created. Leave the `demo/` submodule pointer unchanged unless updating the demo site is the task.

### Rule 8: Release Files Belong to `bin/release`
Never edit `CHANGELOG.md` or `spec.version` in `jekyll-theme-resume.gemspec`; `bin/release` owns both and hand edits conflict with it.

GitHub immutable releases are on. A published release's tag and assets never change and the tag name is never reusable, so a bad release means a new patch version. `publish.yml` uploads the `.gem` before publishing; a later step that edits the release or adds assets will fail. Release only from a verified, pushed `main`.

### Rule 9: Trail Learnings Stay Local
`.trail/` (including `.trail/learnings/`) is gitignored. Never force-add or commit its files.

## 2. Context Pointers

Load the relevant file instead of guessing schemas or layout mechanics.

| Need / Task | Go To | Role |
|---|---|---|
| **All documentation, grouped by need** | [`docs/README.md`](docs/README.md) | Index |
| **First site walkthrough** | [`docs/tutorials/getting-started.md`](docs/tutorials/getting-started.md) | Tutorial |
| **Architecture map & file tree** | [`docs/explanation/architecture.md`](docs/explanation/architecture.md), [`docs/reference/repository-map.md`](docs/reference/repository-map.md) | Explanation, Reference |
| **Site config & `_config.yml`** | [`docs/reference/config.md`](docs/reference/config.md) | Reference |
| **Data schemas & resume sections** | [`docs/reference/data-schemas.md`](docs/reference/data-schemas.md) | Reference |
| **Locale files & RTL setup** | [`docs/reference/locale-keys.md`](docs/reference/locale-keys.md), [`docs/explanation/multilingual-and-rtl-design.md`](docs/explanation/multilingual-and-rtl-design.md) | Reference, Explanation |
| **HTML layouts & data path resolution** | [`docs/reference/layouts.md`](docs/reference/layouts.md) | Reference |
| **Components & include files** | [`docs/reference/includes.md`](docs/reference/includes.md) | Reference |
| **SCSS architecture & dark mode** | [`docs/reference/sass-tokens.md`](docs/reference/sass-tokens.md), [`docs/explanation/dark-mode-approach.md`](docs/explanation/dark-mode-approach.md) | Reference, Explanation |
| **Tests, suites & coverage** | [`docs/reference/testing-suites.md`](docs/reference/testing-suites.md), [`docs/how-to/add-a-test.md`](docs/how-to/add-a-test.md) | Reference, How-to |
| **Validator CLI & build checks** | [`docs/reference/validator-cli.md`](docs/reference/validator-cli.md) | Reference |
| **Accessibility verification** | [`docs/reference/accessibility-coverage.md`](docs/reference/accessibility-coverage.md), [`docs/how-to/verify-accessibility.md`](docs/how-to/verify-accessibility.md) | Reference, How-to |
| **JSON Resume export** | [`docs/reference/json-resume-fields.md`](docs/reference/json-resume-fields.md), [`docs/how-to/publish-json-resume.md`](docs/how-to/publish-json-resume.md) | Reference, How-to |
| **JSON-LD structured data** | [`docs/reference/json-ld-fields.md`](docs/reference/json-ld-fields.md), [`docs/how-to/validate-structured-data.md`](docs/how-to/validate-structured-data.md) | Reference, How-to |
| **Planned features** | [GitHub issues](https://github.com/kmutahar/jekyll-theme-resume/issues) | Status |

## 3. Developer Commands

```bash
# Initialize the demo submodule and install dependencies
git submodule update --init --recursive
bundle install

# Serve the demo with live reload
bundle exec jekyll serve --source demo --destination _site --livereload --incremental

# Validate data schemas and locale parity
./bin/validate-resume demo/_data --all-locales --fail-on-warnings

# Test the theme in a consuming Jekyll site: in its Gemfile, use
#   gem "jekyll-theme-resume", path: "../jekyll-theme-resume"
```

## 4. Troubleshooting

- **Section not appearing**: the section name must be in `site.resume_section_order`, `site.resume_section.<name>` must be `true`, and its data items need `active: true`.
- **Page renders without data**: the page's `lang` has no `languages.<lang>` entry, or its `data_path` folder is missing. Run `./bin/validate-resume <data_dir>`.
- **Dates not localized**: the `enddate` string must match a value in the locale's `present_values`.
- **Files missing from the built gem**: check them against the `spec.files` filter in `jekyll-theme-resume.gemspec`.

## 5. GitHub Issues & Git Workflow

Reference the issue in branches and commits so it closes automatically:
- **Branch**: `feature/<feature-name>` (e.g. `feature/color-themes`)
- **Commit and PR title**: `feat(<scope>): <description> (Closes #<issue_id>)`
