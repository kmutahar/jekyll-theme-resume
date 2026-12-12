# Link translations with hreflang

*Audience: site owners*

Make the language switcher and the `hreflang` tags connect the translations of a page.

You need `url:` set in `_config.yml` so the tags are absolute, and a layout that includes `hreflang.html` (the theme's `resume` and `profile` layouts do; `default` does not).

Generated pages already carry `t_id: resume` (CV pages) and `t_id: profile` (profile pages). Only pages you write yourself need it added. Use those same two values so your pages join the generated ones.

Give every translation of a page the same `t_id`:

```yaml
---
layout: resume
lang: en
permalink: /en/cv/
t_id: resume
---
```

```yaml
---
layout: resume
lang: ar
permalink: /ar/cv/
t_id: resume
---
```

## Check it

Build the site and view the source of one of the pages. It has one `<link rel="alternate" hreflang="...">` per translation, plus `hreflang="x-default"` pointing at the `default_lang` version when that translation exists.
