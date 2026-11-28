# SEO Health Checker

A dead-simple on-page SEO audit script for marketers. Paste in any URL and get a quick report of common SEO issues you can hand off to a developer or fix yourself.

## What it checks

* Missing or too-long `<title>` tag (max 60 chars)
* Missing or too-long meta description (max 160 chars)
* Missing or multiple `<h1>` headings
* Images missing `alt` text
* Missing viewport meta tag (mobile-friendliness)
* Broken internal and external links (HTTP 4xx/5xx or request failure)

## Install

```bash
git clone https://github.com/your-username/seo-health-checker.git
cd seo-health-checker
pip install -r requirements.txt
```

## Run

```bash
python seo_auditor.py https://example.com
```

### Example output

```
SEO Health Report for https://example.com
==================================================

✅ What looks good:
  • Title OK: 'Example Domain'
  • Meta description OK
  • H1 OK: 'Example Domain'
  • All 1 image(s) have alt text
  • Viewport meta tag present
  • Links: 3 internal, 1 external, 4 total

⚠️  1 issue(s) to fix:
  • Title too long (65 chars, max 60): 'Example Domain – A Much Longer Than Necessary Title'

🎉 No issues found — page looks SEO-friendly!
```

## License

MIT. Use freely, fork it, improve it.

## Why this exists

Marketers often need a quick SEO gut-check without installing heavy desktop tools. This is ~100 lines of Python you can run from the terminal, drop into CI, or share with a developer as a starting point.
