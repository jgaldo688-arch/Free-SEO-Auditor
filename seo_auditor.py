#!/usr/bin/env python3
"""
SEO Health Checker

A simple on-page SEO audit tool for marketers.
Run it against any URL to spot common SEO issues:
  * Missing or too-long title tags / meta descriptions
  * Missing H1 heading
  * Images without alt text
  * Broken internal/external links
  * Missing viewport meta tag (mobile)

Usage:
    python seo_auditor.py https://example.com

Outputs a plain-text report you can copy into an email, ticket, or doc.
"""

import sys
from collections import Counter
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup

# --- Thresholds you can tweak ---
MAX_TITLE_LEN = 60
MAX_META_DESC_LEN = 160
REQUEST_TIMEOUT = 15


def fetch(url):
    """Fetch a page and return the response text, or None on failure."""
    headers = {"User-Agent": "SEO-Health-Checker/1.0 (marketing tool)"}
    try:
        resp = requests.get(url, headers=headers, timeout=REQUEST_TIMEOUT)
        resp.raise_for_status()
        return resp.text
    except requests.RequestException as exc:
        print(f"Error fetching {url}: {exc}")
        return None


def audit(url):
    html = fetch(url)
    if html is None:
        sys.exit(1)

    soup = BeautifulSoup(html, "html.parser")
    issues = []
    notes = []

    # Title tag
    title_tag = soup.find("title")
    title = title_tag.get_text(strip=True) if title_tag else ""
    if not title:
        issues.append("Missing <title> tag")
    elif len(title) > MAX_TITLE_LEN:
        issues.append(f"Title too long ({len(title)} chars, max {MAX_TITLE_LEN}): '{title}'")
    else:
        notes.append(f"Title OK: '{title}'")

    # Meta description
    desc_tag = soup.find("meta", attrs={"name": "description"})
    desc = desc_tag.get("content", "").strip() if desc_tag else ""
    if not desc:
        issues.append("Missing meta description")
    elif len(desc) > MAX_META_DESC_LEN:
        issues.append(f"Meta description too long ({len(desc)} chars, max {MAX_META_DESC_LEN})")
    else:
        notes.append("Meta description OK")

    # H1
    h1_tags = soup.find_all("h1")
    if not h1_tags:
        issues.append("Missing <h1> heading")
    elif len(h1_tags) > 1:
        issues.append(f"Multiple <h1> tags found ({len(h1_tags)}) — use only one")
    else:
        notes.append(f"H1 OK: '{h1_tags[0].get_text(strip=True)}'")

    # Images without alt text
    images = soup.find_all("img")
    missing_alt = [img.get("src", "unknown") for img in images if not img.get("alt")]
    if missing_alt:
        issues.append(f"{len(missing_alt)} image(s) missing alt text: {missing_alt[:5]}{'...' if len(missing_alt) > 5 else ''}")
    else:
        notes.append(f"All {len(images)} image(s) have alt text")

    # Viewport meta tag (mobile-friendly)
    viewport = soup.find("meta", attrs={"name": "viewport"})
    if not viewport:
        issues.append("Missing viewport meta tag (page may not be mobile-friendly)")
    else:
        notes.append("Viewport meta tag present")

    # Links
    base = f"{urlparse(url).scheme}://{urlparse(url).netloc}"
    links = soup.find_all("a", href=True)
    broken = []
    internal = 0
    external = 0
    for link in links:
        href = link["href"]
        absolute = urljoin(url, href)
        if urlparse(absolute).netloc == urlparse(url).netloc:
            internal += 1
        else:
            external += 1
        try:
            head = requests.head(absolute, headers={"User-Agent": "SEO-Health-Checker/1.0"}, timeout=8, allow_redirects=True)
            if head.status_code >= 400:
                broken.append((absolute, head.status_code))
        except requests.RequestException:
            broken.append((absolute, "request failed"))

    notes.append(f"Links: {internal} internal, {external} external, {len(links)} total")
    if broken:
        sample = broken[:3]
        issues.append(f"{len(broken)} broken link(s): {sample}{'...' if len(broken) > 3 else ''}")

    # --- Print report ---
    print(f"\nSEO Health Report for {url}\n" + "=" * 50)

    if notes:
        print("\n✅ What looks good:")
        for note in notes:
            print(f"  • {note}")

    if issues:
        print(f"\n⚠️  {len(issues)} issue(s) to fix:")
        for issue in issues:
            print(f"  • {issue}")
    else:
        print("\n🎉 No issues found — page looks SEO-friendly!")

    print()


def main():
    if len(sys.argv) != 2:
        print("Usage: python seo_auditor.py <url>")
        sys.exit(1)
    audit(sys.argv[1])


if __name__ == "__main__":
    main()
