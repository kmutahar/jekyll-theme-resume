# Proof the built HTML

*Audience: theme developers*

Check a built site for dead links and missing assets. To validate resume data instead, see [Validate resume data in CI](validate-in-ci.md).

The proofing task's gem is a development dependency and is never installed for theme consumers, so run these commands from a clone of the theme repository, after `git submodule update --init --recursive` and `bundle install`. To proof a consuming site, build the site first, then run the task from the theme clone and point it at the site's `_site` folder.

```bash
# Dead internal links, broken #anchors, missing images/favicons, hreflang/canonical targets.
bundle exec jekyll build --source demo --destination _site
bundle exec rake proof                                   # proofs ./_site

# Proof a consuming site (config auto-detected next to its _site/, or passed explicitly):
bundle exec rake "proof[../my-site/_site]"
bundle exec rake "proof[../my-site/_site,../my-site/_config.yml]"
```

The task passes when it exits 0 and reports no failures. What the proofer checks and its exemptions are described in [Testing suites](../reference/testing-suites.md#built-html-proofing-semantics).
