#!/usr/bin/env python3
"""Build the Back to the Basics static site.

Single source of truth for chrome: header and footer live in this file.
Reads only approved markdown in content/editions/ and content/posts/,
plus SOURCES.md and research/RESEARCH_MAP.md for reference pages.
Drafts in drafts/ are never read.
"""
import html
import os
import re
import shutil
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "docs")
BASE = "https://meiftikaralam.github.io/back-to-the-basics"
SITE_NAME = "Back to the Basics"
TAGLINE = "Payments, agents, and delivery systems, explained in simple words."
DISCLAIMER = (
    "For educational purposes only. Nothing here is investment, legal, or "
    "employment advice. Company figures are labelled as company figures where "
    "they appear. AI-assisted content can contain mistakes. Check primary "
    "sources before acting on anything you read here."
)


def esc(text):
    return html.escape(text, quote=True)


def inline(text):
    text = esc(text)
    text = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    return text


def md_to_html(md):
    lines = md.splitlines()
    out = []
    i = 0
    in_list = False
    list_tag = "ul"
    in_code = False
    code_buf = []
    para = []

    def flush_para():
        nonlocal para
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>")
            para = []

    def close_list():
        nonlocal in_list
        if in_list:
            out.append(f"</{list_tag}>")
            in_list = False

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if stripped.startswith("```"):
            if in_code:
                out.append("<pre><code>" + esc("\n".join(code_buf)) + "</code></pre>")
                code_buf = []
                in_code = False
            else:
                flush_para()
                close_list()
                in_code = True
            i += 1
            continue
        if in_code:
            code_buf.append(line)
            i += 1
            continue
        if not stripped:
            flush_para()
            close_list()
            i += 1
            continue
        m = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if m:
            flush_para()
            close_list()
            level = len(m.group(1))
            out.append(f"<h{level}>" + inline(m.group(2)) + f"</h{level}>")
            i += 1
            continue
        if stripped in ("---", "***"):
            flush_para()
            close_list()
            out.append("<hr>")
            i += 1
            continue
        if stripped.startswith("> "):
            flush_para()
            close_list()
            out.append("<blockquote><p>" + inline(stripped[2:]) + "</p></blockquote>")
            i += 1
            continue
        m = re.match(r"^[-*]\s+(.*)$", stripped)
        if m:
            flush_para()
            if not in_list or list_tag != "ul":
                close_list()
                out.append("<ul>")
                in_list = True
                list_tag = "ul"
            out.append("<li>" + inline(m.group(1)) + "</li>")
            i += 1
            continue
        m = re.match(r"^\d+[.)]\s+(.*)$", stripped)
        if m:
            flush_para()
            if not in_list or list_tag != "ol":
                close_list()
                out.append("<ol>")
                in_list = True
                list_tag = "ol"
            out.append("<li>" + inline(m.group(1)) + "</li>")
            i += 1
            continue
        para.append(stripped)
        i += 1
    flush_para()
    close_list()
    if in_code:
        out.append("<pre><code>" + esc("\n".join(code_buf)) + "</code></pre>")
    return "\n".join(out)


def read_md(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def first_heading(md, fallback):
    for line in md.splitlines():
        m = re.match(r"^#\s+(.*)$", line.strip())
        if m:
            return m.group(1).strip()
    return fallback


def first_paragraph(md):
    for block in re.split(r"\n\s*\n", md):
        text = block.strip()
        if text and not text.startswith("#") and not text.startswith(">"):
            plain = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
            plain = re.sub(r"[*`#]", "", plain).replace("\n", " ")
            return plain[:157].strip()
    return TAGLINE



def page_title(title):
    """Topic first, brand after, at most 60 characters."""
    base = title.split(" — ")[0].strip()
    candidate = f"{base} | {SITE_NAME}"
    if len(candidate) > 60:
        candidate = f"{base.split(' and ')[0]} | {SITE_NAME}"
    if len(candidate) > 60:
        candidate = f"{base.split(', ')[0]} | {SITE_NAME}"
    while len(candidate) > 60 and " " in base:
        base = base.rsplit(" ", 1)[0]
        candidate = f"{base} | {SITE_NAME}"
    return candidate

def chrome(title, description, canonical_path, body_html, active=""):
    nav = [
        ("index.html", "Home", "home"),
        ("editions.html", "Daily Editions", "editions"),
        ("posts.html", "Posts", "posts"),
        ("research-map.html", "Research Map", "research"),
        ("sources.html", "Sources", "sources"),
        ("about.html", "About", "about"),
    ]
    depth = canonical_path.count("/")
    prefix = "../" * depth
    links = []
    for href, label, key in nav:
        cls = ' class="active"' if key == active else ""
        links.append(f'<a href="{prefix}{href}"{cls}>{label}</a>')
    nav_html = "\n".join(links)
    canonical = f"{BASE}/{canonical_path}"
    json_ld = (
        '{"@context":"https://schema.org","@type":"Blog","name":"'
        + SITE_NAME
        + '","description":"'
        + esc(description)
        + '","url":"'
        + canonical
        + '","author":{"@type":"Person","name":"Iftikar"}}'
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{canonical}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canonical}">
<meta name="twitter:card" content="summary">
<link rel="stylesheet" href="{prefix}assets/style.css">
<link rel="alternate" type="application/rss+xml" title="{SITE_NAME}" href="{prefix}feed.xml">
<script type="application/ld+json">{json_ld}</script>
</head>
<body>
<!-- SITE-HEADER -->
<header class="site-header">
<div class="wrap">
<p class="brand"><a href="{prefix}index.html">{SITE_NAME}</a></p>
<p class="tagline">{TAGLINE}</p>
<nav class="site-nav" aria-label="Main">
{nav_html}
</nav>
</div>
</header>
<!-- /SITE-HEADER -->
<main class="wrap">
{body_html}
<div class="disclaimer"><p>{DISCLAIMER}</p></div>
</main>
<!-- SITE-FOOTER -->
<footer class="site-footer">
<div class="wrap">
<p>{SITE_NAME} by Iftikar. Engineering research on last-mile delivery, quick commerce, and fulfillment.</p>
<p><a href="{prefix}feed.xml">RSS feed</a> · <a href="https://github.com/meiftikaralam/back-to-the-basics">Source on GitHub</a></p>
</div>
</footer>
<!-- /SITE-FOOTER -->
</body>
</html>
"""


def write_page(rel_path, content):
    path = os.path.join(DIST, rel_path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def collect(folder):
    items = []
    full = os.path.join(ROOT, folder)
    if not os.path.isdir(full):
        return items
    for name in sorted(os.listdir(full), reverse=True):
        if name.endswith(".md"):
            md = read_md(os.path.join(full, name))
            slug = name[:-3]
            items.append(
                {
                    "slug": slug,
                    "title": first_heading(md, slug),
                    "description": first_paragraph(md),
                    "html": md_to_html(md),
                    "md": md,
                }
            )
    return items


def listing_html(items, kind):
    if not items:
        return (
            "<p>No approved "
            + kind
            + " yet. The first edition is in review. The research map and "
            "sources pages show what the blog covers and where it reads.</p>"
        )
    rows = []
    for item in items:
        rows.append(
            f'<li><a href="{kind}/{item["slug"]}.html">{esc(item["title"])}</a>'
            f"<p>{esc(item['description'])}</p></li>"
        )
    return '<ul class="listing">' + "\n".join(rows) + "</ul>"


def main():
    if os.path.isdir(DIST):
        shutil.rmtree(DIST)
    os.makedirs(os.path.join(DIST, "assets"))
    open(os.path.join(DIST, ".nojekyll"), "w").close()
    shutil.copy(
        os.path.join(ROOT, "site", "assets", "style.css"),
        os.path.join(DIST, "assets", "style.css"),
    )

    editions = collect("content/editions")
    posts = collect("content/posts")
    pages = []

    home_body = f"""<h1>Quick commerce engineering, explained in simple words</h1>
<p>How orders are assigned, routed, picked, packed, and delivered in minutes. This blog reads the public engineering work of Uber, DoorDash, Swiggy, Blinkit, Zepto, Instacart, Amazon, and Walmart, plus the delivery service providers behind them, and explains the systems in plain language with real numbers.</p>
<p>Each daily edition carries up to three engineering stories and one Learn piece. Regulation, compliance, and hiring run as their own lane, because worker rules and dark store staffing change what the software must do.</p>
<h2>Latest editions</h2>
{listing_html(editions[:5], "editions")}
<h2>Start with the research map</h2>
<p>The <a href="research-map.html">research map</a> lays out the five lanes this blog follows: dispatch and routing, fulfillment and dark stores, networks and providers, people and rules, and the Learn mechanism library. The <a href="sources.html">sources page</a> lists every engineering blog scanned each day.</p>
"""
    write_page(
        "index.html",
        chrome(
            "Payments, Agents and Delivery Systems | Back to the Basics",
            "Daily engineering research on last-mile delivery, quick commerce, dark stores, dispatch, routing, and fulfillment, explained in simple words.",
            "index.html",
            home_body,
            "home",
        ),
    )
    pages.append("index.html")

    write_page(
        "editions.html",
        chrome(
            "Daily Editions | Back to the Basics",
            "Daily editions on dispatch, routing, dark stores, fulfillment, regulation, and hiring in last-mile delivery and quick commerce.",
            "editions.html",
            "<h1>Daily editions</h1>\n" + listing_html(editions, "editions"),
            "editions",
        ),
    )
    pages.append("editions.html")

    write_page(
        "posts.html",
        chrome(
            "Engineering Posts | Back to the Basics",
            "Long-form engineering posts on delivery systems: assignment, routing, arrival-time prediction, dark store fulfillment, and marketplace balance.",
            "posts.html",
            "<h1>Engineering posts</h1>\n" + listing_html(posts, "posts"),
            "posts",
        ),
    )
    pages.append("posts.html")

    for kind, items, active in (
        ("editions", editions, "editions"),
        ("posts", posts, "posts"),
    ):
        for item in items:
            rel = f"{kind}/{item['slug']}.html"
            write_page(
                rel,
                chrome(page_title(item["title"]), item["description"], rel, item["html"], active),
            )
            pages.append(rel)

    sources_md = read_md(os.path.join(ROOT, "SOURCES.md"))
    write_page(
        "sources.html",
        chrome(
            "Sources Scanned Daily | Back to the Basics",
            "The engineering blogs and provider sources scanned daily: Uber, DoorDash, Swiggy Bytes, Instacart, Amazon Science, Walmart, Locus, FarEye, and more.",
            "sources.html",
            md_to_html(sources_md),
            "sources",
        ),
    )
    pages.append("sources.html")

    map_md = read_md(os.path.join(ROOT, "research", "RESEARCH_MAP.md"))
    write_page(
        "research-map.html",
        chrome(
            "Research Map | Back to the Basics",
            "Five research lanes for last-mile delivery engineering: dispatch and routing, dark store fulfillment, networks and providers, people and rules, and the Learn library.",
            "research-map.html",
            md_to_html(map_md),
            "research",
        ),
    )
    pages.append("research-map.html")

    about_body = """<h1>About this blog</h1>
<p>Back to the Basics is an engineering research blog by Iftikar. It covers payments, agents, and delivery systems: how an order is paid for, how software decides who carries it, how routes and arrival times are computed, how dark stores pick and pack in minutes, how demand is forecast for one small store, and how worker rules and hiring change what the software must do.</p>
<p>The blog reads primary sources first: the engineering blogs of Uber, DoorDash, Swiggy, Instacart, Amazon, and Walmart, company reporting from Blinkit, Zepto, and Swiggy Instamart, and the provider platforms that sell dispatch and fulfillment systems. Every edition teaches a mechanism with real numbers, shows the flow of an order step by step, and ends with the measures to watch.</p>
<h2>Earlier writing</h2>
<p>Back to the Basics began on Medium with open banking and system design. The same approach now covers payments, agents, and delivery systems. The earlier posts:</p>
<ul>
<li><a href="https://medium.com/@backtothebasics/what-exactly-is-a-tpp-in-open-banking-explained-with-real-world-examples-57d143e7e47a">What Exactly is a TPP in Open Banking?</a> (Jun 8, 2025)</li>
<li><a href="https://medium.com/@backtothebasics/credit-card-vs-open-banking-payments-dive-deep-8c1848aa2e20">Credit Card vs. Open Banking Payments</a> (Jun 2, 2025)</li>
<li><a href="https://medium.com/@backtothebasics/understanding-open-banking-what-it-is-and-how-it-benefits-consumers-and-businesses-9fa574282db2">Understanding Open Banking</a> (Oct 5, 2024)</li>
<li><a href="https://medium.com/@backtothebasics/how-to-start-with-system-design-fc87f6a86897">How to start with system design?</a> (Sep 28, 2024)</li>
</ul>
<h2>About the author</h2>
<p>By Iftikar, a senior software engineer with over 15 years in software, including seven years in big tech payments, where he helped launch a co-branded credit card used by 1.6 million cardholders and built payment capabilities for checkout-free stores. He advises engineering leadership on last-mile delivery and quick commerce systems, and writes about the systems behind them in simple words.</p>
<h2>How it is made</h2>
<p>Every edition is researched, drafted, and checked before review: figures footed against their sources, terms explained at first mention, a humanizer pass, and a second re-read. Nothing publishes without the author's approval. Company figures are labelled as company figures. Where only secondary sources are reachable, the edition names that limit.</p>
"""
    write_page(
        "about.html",
        chrome(
            "About | Back to the Basics",
            "About Back to the Basics: payments, agents, and delivery systems explained in simple words by Iftikar, senior software engineer.",
            "about.html",
            about_body,
            "about",
        ),
    )
    pages.append("about.html")

    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    sitemap_urls = "\n".join(
        f"<url><loc>{BASE}/{p}</loc><lastmod>{today}</lastmod></url>" for p in pages
    )
    write_page(
        "sitemap.xml",
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + sitemap_urls
        + "\n</urlset>\n",
    )
    write_page("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")

    feed_items = []
    for item in editions + posts:
        kind = "editions" if item in editions else "posts"
        feed_items.append(
            f"<item><title>{esc(item['title'])}</title>"
            f"<link>{BASE}/{kind}/{item['slug']}.html</link>"
            f"<description>{esc(item['description'])}</description>"
            f"<guid>{BASE}/{kind}/{item['slug']}.html</guid></item>"
        )
    write_page(
        "feed.xml",
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0"><channel>'
        f"<title>{SITE_NAME}</title><link>{BASE}/</link>"
        f"<description>{TAGLINE}</description>"
        + "\n".join(feed_items)
        + "</channel></rss>\n",
    )

    print(f"Built {len(pages)} pages, {len(editions)} editions, {len(posts)} posts.")


if __name__ == "__main__":
    main()
