# Set a Content Security Policy

*Audience: site owners*

Add a `Content-Security-Policy` header at your web host that still lets the theme's pages work. The theme ships no CSP header. Which inline code it emits, and the directive that governs each piece, is listed in [Content Security Policy](../reference/config.md#14-content-security-policy).

## 1. Hash the inline code

Run in your site root after `bundle exec jekyll build` (Ruby only, no extra gems):

```bash
ruby -rdigest -rbase64 -e '
  tags = Dir["_site/**/*.html"].flat_map do |f|
    File.read(f, encoding: "UTF-8").scan(%r{<(script|style)(?![^>]*\s(?:src|type="application/(?:ld\+)?json"))[^>]*>(.*?)</\1>}m)
  end
  tags.uniq.each { |tag, body| puts "#{tag == "script" ? "script-src" : "style-src"} \x27sha256-#{Base64.strict_encode64(Digest::SHA256.digest(body))}\x27" }'
```

Each output line names the directive to add the hash to. Hashes cover the exact bytes between the tags, whitespace included, so hash the files you actually serve (after any minification).

## 2. Write the header

Start from this policy for a site without analytics, replacing the `sha256-...` entries with your hashes (one entry per output line of step 1, however many there are):

```text
Content-Security-Policy:
  default-src 'self';
  script-src 'self' 'sha256-...' 'sha256-...';
  style-src 'self' https://fonts.googleapis.com 'sha256-...';
  font-src 'self' https://fonts.gstatic.com;
  style-src-attr 'unsafe-inline';
  script-src-attr 'none';
  img-src 'self' https: data:;
  object-src 'none'; base-uri 'self'; frame-ancestors 'self'
```

- The generated 500 page's Reload button (also on a 503 page or one with `show_reload: true`) uses an inline `onclick`, which `script-src-attr 'none'` blocks. To allow it, replace that directive with `script-src-attr 'unsafe-hashes' 'sha256-<hash of window.location.reload();>'`.
- `style-src-attr 'unsafe-inline'` covers the few inline `style` attributes. Removing it needs those attributes moved into CSS.
- With analytics, add the Google hosts you use (for GA4: `https://www.googletagmanager.com` in `script-src`, `https://*.google-analytics.com` in `connect-src`). Tag Manager can load arbitrary tags, which a strict policy cannot control.

## 3. Check it

Deploy, open a CV page, a profile page, a 404 page and the 500 page with the browser console open, and look for "Content Security Policy" errors. With none, and the fonts and dark mode working, the policy fits.

A hash changes whenever the inline code changes: the theme's scripts can change on upgrade, and the analytics snippet changes with your ID. Repeat step 1 after each upgrade or config change.
