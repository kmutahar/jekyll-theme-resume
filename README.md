<h1 align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="branding/logo/stacked-on-dark.svg">
    <img src="branding/logo/stacked-color.svg" alt="jekyll-theme-resume" width="220">
  </picture>
</h1>

<div align="center">

[![CI Test Suite](https://github.com/kmutahar/jekyll-theme-resume/actions/workflows/ci.yml/badge.svg)](https://github.com/kmutahar/jekyll-theme-resume/actions/workflows/ci.yml) [![Latest release](https://img.shields.io/github/v/release/kmutahar/jekyll-theme-resume?display_name=tag)](https://github.com/kmutahar/jekyll-theme-resume/releases) [![Gem Version](https://badge.fury.io/rb/jekyll-theme-resume.svg?icon=si%3Arubygems)](https://badge.fury.io/rb/jekyll-theme-resume)

</div>

A Jekyll theme that builds a multilingual resume/CV website from YAML files. It ships English, Arabic, Spanish, French, German, and Urdu (left-to-right and right-to-left), and you can add any other language from your site alone.

[Website](https://jekyll-theme-resume.mutahar.me/) · [Live demo](https://jekyll-theme-resume.mutahar.me/demo/) · [RubyGems](https://rubygems.org/gems/jekyll-theme-resume) · [Source](https://github.com/kmutahar/jekyll-theme-resume)

**Jump to:** [Features](#features) · [Requirements](#requirements) · [Quick start](#quick-start) · [Gotchas](#gotchas) · [Documentation](#documentation) · [Development](#development)

## Features

**Content and languages**

- **One layout for every language:** UI strings, month names, fonts (such as Cairo for Arabic and Noto Nastaliq Urdu for Urdu), and text direction come from `_data/locales/<lang>.yml`.
- **14 resume sections:** experience, education, certifications, courses, volunteering, projects, skills, recognitions, associations, languages, links, interests, publications, and references. You choose which ones show, and in what order.
- **Automatic pages:** CV and profile pages are generated for each configured language. Pages you write yourself take precedence.
- **Data validation:** build-time checks and the `validate-resume` command cover schemas, dates, URLs, and parity between languages.

**Presentation**

- **Dark mode:** follows the system preference, with an optional toggle that remembers the choice.
- **Print and PDF styles**, with URLs kept left-to-right inside right-to-left text.
- **Accessibility:** semantic landmarks, keyboard navigation, localized skip links, and labelled social controls. See [coverage and known limitations](docs/reference/accessibility-coverage.md).
- **Favicons and SEO:** favicon set you can override, canonical tags, sitemap, and feed.

**Machine-readable output**

| Output | Where | Default | Setting |
|---|---|---|---|
| [JSON Resume](docs/reference/json-resume-fields.md) | `/<lang>/resume.json` and `/resume.json` | On | `json_resume.enabled` |
| [JSON-LD](docs/reference/json-ld-fields.md) (Schema.org `ProfilePage` and `Person`) | Each CV page | On | `json_ld.enabled` |
| [`llms.txt`](docs/reference/config.md#13b-llmstxt) | `/llms.txt` | Off | `llms_txt.enabled` |
| [Plain text and Markdown for ATS forms](docs/reference/config.md#13c-ats-plain-text-export) | `/exports/<lang>/resume.txt` and `resume.md` | Off | `ats_export.enabled` |

None of these outputs guarantees ATS parsing or search rich results.

> [!IMPORTANT]
> JSON Resume and the JSON-LD in each CV page are on by default; turning off one does not turn off the other. Both can include your email, phone, location, and social links; the ATS export, if enabled, can include your email, phone, and location. Set `json_resume.privacy.export_contact_info: false` to leave out email, phone, location, and WhatsApp; other social links are still exported. See [what is exported](docs/reference/json-resume-fields.md#contact-fields-by-privacy-setting).

## Requirements

- Ruby 3.3 or newer (CI tests 3.3, 3.4, and 4.0).
- Bundler.
- Jekyll `~> 4.4`, installed by Bundler with the theme.
- Git, to copy the sample data in the quick start.

The theme depends on `jekyll-feed`, `jekyll-seo-tag`, `jekyll-sitemap`, and `jekyll-redirect-from`. Jekyll loads them when `theme:` is set.

## Quick start

This builds an English and Arabic site. The [Getting Started tutorial](docs/tutorials/getting-started.md) walks through the same steps with the expected result of each.

1. In a new folder, create a `Gemfile`:

   ```ruby
   source "https://rubygems.org"

   group :jekyll_plugins do
     gem "jekyll-theme-resume"
   end
   ```

2. Create `_config.yml`:

   ```yaml
   theme: jekyll-theme-resume
   title: "Jane Doe"
   url: "https://example.com"

   languages:
     en:
       data_path: en        # _data/en/*
       url: /en/cv/
       header_intro: true
       name: "Jane Doe"
       resume_title: "Senior Product Manager"
     ar:
       data_path: ar        # _data/ar/*
       url: /ar/cv/
       header_intro: true
       name: "جين دو"
       resume_title: "مديرة منتج أولى"

   default_lang: en

   display_header_contact_info: true   # show contact details on the CV
   contact_info:
     email: "jane.doe@example.com"

   resume_section:
     experience: true
     education: true
     projects: true
     skills: true

   resume_section_order:
     - experience
     - education
     - projects
     - skills
   ```

3. Install the theme and copy the sample data:

   ```bash
   bundle install
   git clone https://github.com/kmutahar/jekyll-theme-resume-demo.git ../jekyll-theme-resume-demo
   mkdir -p _data
   cp -r ../jekyll-theme-resume-demo/_data/en ../jekyll-theme-resume-demo/_data/ar _data/
   ```

4. Start the site:

   ```bash
   bundle exec jekyll serve
   ```

5. Open `http://localhost:4000/en/cv/` or `http://localhost:4000/ar/cv/`, then replace the sample content in `_data/` with your own.

[`_config.sample.yml`](_config.sample.yml) shows the other settings with comments.

Each language reads the folder named by its [`data_path`](docs/reference/config.md#3-languages). Use one folder per language, even on a one-language site. Dot paths such as `"2025-06.v1"` select nested, versioned data, and `""` reads `_data/` itself. To change UI text or add a language, see [Override locale strings](docs/how-to/override-locale-strings.md) and [Add a language](docs/how-to/add-a-language.md).

## Gotchas

- **Keep the gem inside `group :jekyll_plugins`**, or list `jekyll-theme-resume` under `plugins:` in `_config.yml`. A plain `gem` line plus `theme:` does not load the page generators or the validator.
- **Some summaries are hidden by default.** Set `enable_summary: true` to show experience, volunteering, and course summaries and project descriptions.
- **A section needs two things to show:** `resume_section.<name>: true` and an entry in `resume_section_order`. Items in its data file also need `active: true` (except interests). The languages section also needs `resume_section.lang_header` off; when it is on, languages go in the header contact row, which needs `display_header_contact_info: true`.
- **Restart `jekyll serve` after editing `_config.yml`.**
- **Upgrading from v0.9.0?** The gem was renamed from `bilingual-jekyll-resume-theme` to `jekyll-theme-resume`, so change your `Gemfile` line and `theme:`. The `resume-en` and `resume-ar` layouts and the `*_en` and `*_ar` config keys are gone, with no aliases. Follow the [migration guide](docs/how-to/migrate-v0.9-to-v1.0.md).

For other problems, see [Troubleshoot builds](docs/how-to/troubleshoot-builds.md).

## Documentation

| I want to... | Go to |
|---|---|
| Build my first site | [Getting Started](docs/tutorials/getting-started.md) |
| Do one task, such as adding a language or validating in CI | [How-to guides](docs/README.md#how-to-guides) |
| Look up a setting or schema | [Configuration](docs/reference/config.md), [Data schemas](docs/reference/data-schemas.md), [Locale keys](docs/reference/locale-keys.md) |
| Check my data | [Validator and build checks](docs/reference/validator-cli.md) |
| Understand the design | [Explanation](docs/README.md#explanation) |
| See what changed | [Changelog](CHANGELOG.md) |

The [documentation index](docs/README.md) lists every page.

## Development

```bash
git clone https://github.com/kmutahar/jekyll-theme-resume.git
cd jekyll-theme-resume
git submodule update --init --recursive   # demo site
bundle install

# Serve the six-language demo
bundle exec jekyll serve --source demo --destination _site --livereload --incremental

# Full check before a pull request: demo build, rake, and gem build
bin/verify
```

Run one step at a time when debugging:

```bash
bundle exec jekyll build --source demo --destination _site
bundle exec jekyll clean

bundle exec rake                    # data validation, key check, RuboCop, tests
./bin/validate-resume demo/_data    # or: bundle exec rake validate
./bin/check-data-keys demo/_data    # or: bundle exec rake check_data_keys

# Check built HTML (not part of the default rake task)
bundle exec rake "proof[_site,demo/_config.yml]"

# Inspect the packaged files (must include locales and bin, exclude tests), then remove the gem
gem build jekyll-theme-resume.gemspec
gem spec jekyll-theme-resume-*.gem files
rm -f jekyll-theme-resume-*.gem

# Dependencies (bundle update changes installed versions)
bundle outdated
bundle update
```

Maintainers release with `./bin/release <version>` or `./bin/release --bump`, which update the changelog and gemspec version, commit, tag, and push to origin. The push publishes the gem and an immutable GitHub release, so run it only from a verified `main`.

| Path | Holds |
|---|---|
| `_layouts/`, `_includes/` | HTML templates and components |
| `_sass/`, `assets/` | Styles, CSS entry points, and favicons |
| `_data/` | Locale files and the social network list |
| `_plugins/` | Generators for CV pages, error pages, and exports, plus build-time validation |
| `lib/` | Gem entry point, validator, and export builders |
| `bin/` | `validate-resume`, `check-data-keys`, `verify`, `release` |
| `test/` | Test suites |
| `demo/` | Demo site (submodule) with sample data in six languages |
| `docs/` | Documentation |

The [repository map](docs/reference/repository-map.md) has the full tree.

## Contributing

Report bugs and request features in [GitHub Issues](https://github.com/kmutahar/jekyll-theme-resume/issues). Pull requests are welcome; project rules are in [AGENTS.md](AGENTS.md), and everyone taking part follows the [Code of Conduct](CODE_OF_CONDUCT.md). Report security problems privately, as described in the [Security Policy](SECURITY.md).

## License

[MIT](LICENSE.txt). Created and maintained by Khaldoon Mutahar.

This theme was originally forked from [Joel Glovier's resume template](https://github.com/jglovier/resume-template/) and has since become a separate theme.
