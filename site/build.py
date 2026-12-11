#!/usr/bin/env python3
"""Build the Back to the Basics static site.

Single source of truth for chrome: header and footer live in this file.
Reads only approved markdown in content/editions/ and content/posts/,
plus SOURCES.md and research/RESEARCH_MAP.md for reference pages.
Drafts in drafts/ are never read.
"""
import html
import json
import os
import re
import shutil
from datetime import datetime, timezone
from email.utils import format_datetime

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


STOPWORDS = {
    "a", "an", "the", "to", "in", "on", "of", "for", "and", "with",
    "into", "by", "at", "from", "over", "under", "per", "its", "their",
}


def clean_description(text, limit=160):
    """A search snippet that ends at a word boundary, never mid-word."""
    text = re.sub(r"\s+", " ", text).strip()
    if len(text) <= limit:
        return text
    cut = text[: limit - 1].rsplit(" ", 1)[0].rstrip(",;:—-")
    dangling = STOPWORDS | {"dark", "single", "indian", "residential"}
    while cut:
        last = cut.rsplit(" ", 1)[-1].lower().strip(",;:")
        if last in dangling or last.endswith(("ing", "ed")):
            cut = cut.rsplit(" ", 1)[0].rstrip(",;:—-")
        else:
            break
    return cut + "…"


def first_paragraph(md):
    for block in re.split(r"\n\s*\n", md):
        text = block.strip()
        if text and not text.startswith("#") and not text.startswith(">"):
            plain = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
            plain = re.sub(r"[*`#]", "", plain).replace("\n", " ")
            return clean_description(plain)
    return TAGLINE


# Hand-checked search titles for the published archive: topic first,
# numbers kept, whole title at most 60 characters with the brand.
# The page H1 is unchanged; only the <title> tag uses these.
TITLE_OVERRIDES = {
    "2024-01": "Seattle per-offer pay, Walmart drones",
    "2024-02": "Shadowfax funds delivery network",
    "2024-03": "Walmart routing, Blinkit breaks even",
    "2024-04": "NYC delivery pay rises to $19.56",
    "2024-05": "Uber machine learning platform",
    "2024-06": "Colorado: 60 seconds to decide",
    "2024-07": "Proposition 22 upheld, picker batching",
    "2024-08": "Electric van routes by energy",
    "2024-09": "ShipBob builds regional hubs",
    "2024-10": "Blinkit store economics, EU rules",
    "2024-11": "Instamart megapods, staggered promises",
    "2024-12": "Delivery Hero middle-mile routing",
    "2025-01": "Seattle deactivation rights",
    "2025-02": "India registers its gig workers",
    "2025-03": "DoorDash precomputes travel times",
    "2025-04": "NYC pay floor rises to $21.44",
    "2025-05": "Karnataka gig law, 316 dark stores",
    "2025-06": "Amazon maps 2.8 million addresses",
    "2025-07": "Uber value functions, Bmart timing",
    "2025-08": "Fresh groceries, robot traffic models",
    "2025-09": "Fraud found in days, delivery robot",
    "2025-10": "Blinkit owns stock, IKEA buys Locus",
    "2025-11": "India gig-worker social security law",
    "2025-12": "Instacart checkout inside ChatGPT",
    "2026-01": "NYC pay floor reaches grocery apps",
    "2026-02": "Energy-aware routing for EV fleets",
    "2026-03": "DoorDash real-time fraud rules engine",
    "2026-04": "NYC delivery pay rises to $22.13",
    "2026-05": "Instamart foundation-model forecasting",
    "2026-06": "DoorDash Assistant grounds agents",
    "2026-07": "Blinkit profit, Instamart break-even",
    "2026-08": "Bengaluru consent win, Trimble agent",
    "2026-09": "NYC recovers $131.5M from DoorDash",
    "2026-10": "DoorDash dispatch rebuild, Swiggy ETA",
    "2026-11": "Walmart reaches 60% in 30 minutes",
    "2026-12-10": "DoorDash dispatch learning, Instamart",
}


def slug_date(slug):
    """Edition date from its slug: YYYY-MM-DD, or the first of YYYY-MM."""
    m = re.match(r"^(\d{4})-(\d{2})(?:-(\d{2}))?$", slug)
    if not m:
        return None
    return datetime(int(m.group(1)), int(m.group(2)), int(m.group(3) or 1),
                    tzinfo=timezone.utc)


def page_title(title, slug=""):
    """Topic first, brand after, at most 60 characters, whole words only."""
    suffix = f" | {SITE_NAME}"
    if slug in TITLE_OVERRIDES:
        return TITLE_OVERRIDES[slug] + suffix
    base = title.split(" — ")[0].strip()
    if len(base + suffix) <= 60:
        return base + suffix
    budget = 60 - len(suffix)
    for sep in (", and ", " and ", ", "):
        clause = base.split(sep)[0].strip()
        if 20 <= len(clause) <= budget:
            return clause + suffix
    words, out = base.split(), ""
    for word in words:
        nxt = f"{out} {word}".strip()
        if len(nxt) > budget:
            # Keep a number that completes the phrase, up to 65 total.
            if re.search(r"\d", word) and len(nxt + suffix) <= 65:
                out = nxt
            break
        out = nxt
    while out and out.rsplit(" ", 1)[-1].lower().strip(",;:") in STOPWORDS:
        out = out.rsplit(" ", 1)[0]
    return out.rstrip(",;:") + suffix

def chrome(title, description, canonical_path, body_html, active="",
           article_date=None, headline=None):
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
    author = {"@type": "Person", "name": "Iftikar", "url": f"{BASE}/about.html"}
    if article_date is not None:
        og_type = "article"
        published_meta = (
            f'<meta property="article:published_time" '
            f'content="{article_date.strftime("%Y-%m-%d")}">\n'
            f'<meta property="article:author" content="Iftikar">'
        )
        ld = {
            "@context": "https://schema.org",
            "@type": "BlogPosting",
            "headline": headline or title,
            "description": description,
            "url": canonical,
            "mainEntityOfPage": canonical,
            "datePublished": article_date.strftime("%Y-%m-%d"),
            "author": author,
            "isPartOf": {"@type": "Blog", "name": SITE_NAME, "url": f"{BASE}/"},
        }
    else:
        og_type = "website"
        published_meta = ""
        ld = {
            "@context": "https://schema.org",
            "@type": "Blog",
            "name": SITE_NAME,
            "description": description,
            "url": canonical,
            "author": author,
        }
    json_ld = json.dumps(ld, ensure_ascii=False)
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
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:url" content="{canonical}">
{published_meta}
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
                chrome(
                    page_title(item["title"], item["slug"]),
                    item["description"],
                    rel,
                    item["html"],
                    active,
                    article_date=slug_date(item["slug"]),
                    headline=item["title"],
                ),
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
            "Five research lanes for last-mile delivery engineering: dispatch and routing, dark store fulfillment, networks, people and rules, and the Learn library.",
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

    def lastmod_for(path):
        m = re.match(r"^(?:editions|posts)/(.+)\.html$", path)
        d = slug_date(m.group(1)) if m else None
        return d.strftime("%Y-%m-%d") if d else today

    sitemap_urls = "\n".join(
        f"<url><loc>{BASE}/{p}</loc><lastmod>{lastmod_for(p)}</lastmod></url>"
        for p in pages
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
        d = slug_date(item["slug"])
        pub = f"<pubDate>{format_datetime(d)}</pubDate>" if d else ""
        feed_items.append(
            f"<item><title>{esc(item['title'])}</title>"
            f"<link>{BASE}/{kind}/{item['slug']}.html</link>"
            f"<description>{esc(item['description'])}</description>"
            f"{pub}"
            f'<guid isPermaLink="true">{BASE}/{kind}/{item["slug"]}.html</guid></item>'
        )
    write_page(
        "feed.xml",
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel>'
        f"<title>{SITE_NAME}</title><link>{BASE}/</link>"
        f"<description>{TAGLINE}</description>"
        f'<atom:link href="{BASE}/feed.xml" rel="self" type="application/rss+xml"/>'
        f"<lastBuildDate>{format_datetime(datetime.now(timezone.utc))}</lastBuildDate>"
        + "\n".join(feed_items)
        + "</channel></rss>\n",
    )

    print(f"Built {len(pages)} pages, {len(editions)} editions, {len(posts)} posts.")


if __name__ == "__main__":
    main()
