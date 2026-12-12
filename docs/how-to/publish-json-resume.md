# Publish the JSON Resume export

*Audience: site owners*

Serve the localized JSON Resume documents the theme generates, and make sure hosts and CV pages expose them correctly. Field mappings are in the [JSON Resume fields reference](../reference/json-resume-fields.md).

The routes the theme generates (`/<lang>/resume.json` for every language, plus `/resume.json` from the default language) are described in the [JSON Resume export reference](../reference/json-resume-fields.md).

## 1. Check what the export contains

Build the site and open `/en/resume.json` (for example `http://localhost:4000/en/resume.json` while serving locally). Which contact details appear depends on what the CV shows: see [Visibility and privacy](../reference/json-resume-fields.md#visibility-and-privacy), and [Contact fields by privacy setting](../reference/json-resume-fields.md#contact-fields-by-privacy-setting) for a field-by-field table. To keep address, phone and email out of the JSON while the CV still shows them, set `json_resume.privacy.export_contact_info: false`; every supported social network except WhatsApp is still exported (`social_links.email` never is). Entries in `references.yml` are exported too, so publish only what each referee agreed to make public.

View the source of a CV page. Its `<head>` advertises that language's export:

```html
<link rel="alternate" type="application/json" href="/en/resume.json" hreflang="en">
```

## 2. Serve the files as JSON

Jekyll emits `.json` files; the web host must serve them with `Content-Type: application/json`. This plugin cannot set HTTP headers on a static host. After deploying, run `curl -I https://example.com/en/resume.json` with your domain and check the `Content-Type` line.

## 3. Optionally enrich skills

Add `level_label` and `keywords` to a `skills.yml` entry:

```yaml
# A skills.yml entry; translate content in each language's data folder.
- skill: Web development
  active: true
  level: 4
  level_label: Advanced
  keywords:
    - Ruby
    - Jekyll
```
