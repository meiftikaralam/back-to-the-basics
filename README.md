# Back to the Basics

Payments, agents, and delivery systems, explained in simple words. How an order is paid for, how software decides who carries it, how it is assigned, routed, picked, packed, and delivered in minutes, and what the systems cost to run.

Back to the Basics began on Medium with open banking and system design: https://medium.com/@backtothebasics. The same approach now covers payments, agents, and delivery systems.

By Iftikar. A senior software engineer with over 15 years in software, including seven years in big tech payments, writing in simple words about payment technology, delivery systems, and the operations behind them.

## What this blog covers

- Payments and checkout: card and account-to-account flows, authorization, settlement, and fraud checks.
- Agents in operations: software agents that decide, route, forecast, and check, with humans signing off.
- Dispatch and assignment: matching riders, drivers, and shoppers to orders in real time.
- Routing and arrival-time prediction: road graphs, traffic, and machine learning corrections.
- Dark stores and micro-fulfillment: store placement, picking, packing, and inventory locks.
- Demand forecasting and assortment: what each small store stocks before the day starts.
- Marketplace balance: supply incentives, batching, pay, and delivery quality.
- Fulfillment networks: stores as fulfillment points, middle-mile routing, and same-day delivery.
- Regulation, compliance, and hiring: worker classification, minimum pay, safety, and dark store staffing.
- Delivery service providers: orchestration platforms, third-party logistics, and their engineering updates.

## How it is made

This blog follows the same discipline as islamicfintech.org, adapted for engineering readers. Every edition is researched from primary engineering blogs and company sources first. Every draft goes through a reader test, a humanizer pass, figure footing, and a second re-read before review. Nothing publishes without Iftikar's approval. Drafts stay in `drafts/` and enter `content/editions/` only after approval.

The daily edition carries up to three engineering stories and one Learn piece. A story earns its place when it teaches a mechanism with real numbers: a new dispatch method, a routing result, a fulfillment design, a regulation that changes system design, or a hiring shift that changes capacity.

## Repository layout

- `content/editions/` holds approved daily editions in markdown. The site build reads only this folder.
- `content/posts/` holds approved long-form engineering posts.
- `drafts/` holds work awaiting review. The build never reads this folder.
- `SOURCES.md` lists the engineering blogs and provider sources scanned each day.
- `TEMPLATE.md` is the daily edition template.
- `WRITING_RULES.md` carries the adapted writing rules for this blog.
- `news-index.md` records every story seen, published or reviewed in draft.
- `concepts-log.md` records every Learn concept explained, so concepts do not repeat without new depth.
- `research/RESEARCH_MAP.md` maps the topic taxonomy and the open research questions.
- `research/DAILY_ROUTINE.md` is the daily research and drafting routine.
- `site/build.py` builds the static site from approved markdown into `docs/`, which GitHub Pages serves. The header and footer come from one place in that file. Deploy means build, commit, and push. A GitHub Actions workflow can replace the manual deploy once the token carries workflow scope.
- `docs/` is the build output. It is not tracked in git.

## Build

```bash
python3 site/build.py
```

The build writes `docs/` with one page per approved edition and post, an index page, an editions list, a posts list, an about page, a sources page, `sitemap.xml`, `robots.txt`, and `feed.xml`. Core content and navigation work with JavaScript disabled.

## Copyright and reuse

Copyright Iftikar. All rights reserved. This content is published for reading and learning. It may not be copied for commercial use, business development, or republication without written permission. Short quotations with a link back to the original page are welcome. Company names and product names belong to their owners. This blog is independent and is not affiliated with any company it covers.

## Disclaimer

For educational purposes only. Nothing here is investment, legal, or employment advice. Company figures are labelled as company figures where they appear. AI-assisted content can contain mistakes. Check primary sources before acting on anything you read here.
