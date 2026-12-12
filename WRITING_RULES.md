# Writing rules for Back to the Basics

## TLDR rule (Iftikar, Dec 12, 2026) — this section governs daily editions

Purpose: keep Iftikar up to date with the news. Very simple TLDR executive summary. Crisp and short.

- No filtering. The five gates and the 90-point scorecard no longer decide what runs. Everything relevant found in the daily scan runs, grouped by topic. Duplicates and already-covered items with nothing new stay out; a material update on a covered story runs as a short item with a bracket link to the earlier edition.
- Each item: a plain headline, then short connected paragraphs in story flow (story persona below). What happened, the key numbers, why it happened, and what it changes underneath, with the source link at the end. No bullet lists for stories, no bold labels (Iftikar, Dec 12, 2026 voice review).
- Engineering detail: when a source carries good engineering detail (a real mechanism, architecture, algorithm, or measured result), explain it in simple words inside the story flow, in a few extra sentences. Depth lives there, nowhere else.
- No mandatory Learn piece, no worked example, no measures-to-watch section, no long narrative. A Learn explainer runs only when the engineering detail deserves it, and stays short.
- Whole edition reads in about 3 to 5 minutes. Simple words, short sentences, acronyms spelled out, companies and places identified, non-USD amounts with a USD anchor, company figures labelled, figures footed. Those basics below still apply.
- Title leads with the day's searchable topics, brand after, 60 characters or under with numbers kept.

- Reader questions (Iftikar, Dec 12, 2026, from his voice review): write for an engineer ramping up on last-mile delivery, safety, and compliance who wants the point fast. Each item answers inside the story flow, with no labels: what happened, why it matters, the technical impact or how it works underneath, and any key term (dark store, batching window, unit economics) explained where it appears. Regulation items say plainly whether it is a proposal or a law and whether it is a compliance issue. Provider items say what company this is. Easily confused pairs (drone vs robot, operator vs platform) get the difference that matters. Technical news focus; this blog does not follow the islamicfintech.org format.

- Story persona (Iftikar, Dec 12, 2026 voice review, supersedes bullet labels): write like a news story a reader follows without effort. The persona is a clear guide who makes things clear to readers. Each item flows in short connected paragraphs: who, what happened, why it happened or why they did it (call out the reason plainly, e.g. orders too small, causing a loss on each delivery, so they closed it), then what it changes underneath. Bridge sentences between ideas; never jump. A term (dark store, batching window, unit economics) is explained where it naturally appears, connected to the previous sentence, never dropped in cold. Never relate news to "our platform" or "we" — the reader is reading news, not an internal brief. No bold question labels in the text; the questions are answered inside the story flow. Still TLDR: short, crisp, no filtering, whole edition 3 to 5 minutes.
- Approval gate unchanged: draft first, publish only on Iftikar's explicit approval.

The sections below are the Dec 10 rules. They apply to backfill-style long pieces and posts when Iftikar asks for depth. For daily editions, the TLDR rule above wins wherever they conflict.

Adapted from Iftikar's islamicfintech.org writing rules on December 10, 2026. The discipline is the same. The subject is engineering, so the examples, terms, and diagrams change.

## Voice and basics

- Write in simple words, short sentences. Explain mechanics deeply: what the customer submits, what the system decides, what the rider or picker does next, and where the money and the goods move.
- More depth means crisper and simpler. Teach one mechanism at a time.
- No questions to the reader in blog prose, including headings. Statements only.
- No "X, not Y" contrast flourishes. No "think of it as" analogies. No plumbing, machinery, or engine metaphors for processes. Plain direct comparisons and short plain sentences.
- No bold-labelled prose. No staged openers, inflated significance, stock AI words, or one-line philosophical closers.
- One term throughout a piece. Pick rider, driver, Dasher, or delivery partner for the company in the story, define it once, and keep it.
- Cut sentences that add nothing.
- Writing consistency is a trust signal. Same voice and simple format across editions and posts.

## Reader test, run before handover every time

Read the draft as a software engineer who is new to delivery systems. Fix every gap before Iftikar sees it.

- Every acronym is spelled out at first mention: ETA (estimated time of arrival), VRP (vehicle routing problem), SKU (stock keeping unit, one distinct product variant), MIP (mixed-integer program), RL (reinforcement learning).
- Every company is identified at first mention by what it does and where it operates. Zepto is an Indian quick commerce company. DoorDash is a United States delivery marketplace. Instamart is Swiggy's quick commerce arm in India.
- Every place carries its country or state where a reader outside that market needs it. Bengaluru carries India. Seattle carries Washington.
- Every amount in a non-USD currency carries a USD anchor at one stated rate per story.
- Timelines run in calendar order.
- Territory check: read the last three editions. A new event can still repeat covered ground. On thin days, show the closest filtered candidates with gate reasons before asking approval.
- Check the company's own engineering blog and releases before failing a candidate for a missing angle.
- Second re-read recorded before approval is asked. Figures checked against their source and footed against each other.

## Numbers

- Foot every figure before handover. Recompute rates, percentages, and per-order amounts against their sources. State the base where a percentage carries meaning.
- Simple division and multiplication steps stay out of the text. State the result plainly. The steps live in the flow diagram or the worked example table where a reader needs them.
- Delivery time budgets are stated as a budget: picking minutes, handover minutes, riding minutes. A total promise without its parts teaches nothing.
- Company figures are labelled as company figures. Estimates from job postings, analyst counts, and third-party trackers are labelled as estimates.

## Structure of an edition piece

- Open with a 10-second highlight in plain sentences: what happened, the key numbers, why it matters. No bold label heading.
- Then explain the terms used in the highlight, in flowing prose.
- Then so what, how it works, impact, and a worked example, in short sentences, one idea each, with bridge sentences. Follow the reader's question order: what it is, why it is happening, how it works, who runs it, who it affects.
- Where an order, goods, or money moves, the steps live in a flow diagram showing who hands what to whom, read top to bottom, with a bridge sentence before it and a plain reading after it.
- No named-person opening example. Worked examples use plain numbers: one order, one store, one rider, one city zone.
- End with a plain conclusion and the measures to watch.
- Compare against the alternatives where a reader needs it. A dispatch story compares against nearest-rider assignment. A dark store story compares against store fulfillment and warehouse fulfillment. A provider story compares building the system against buying the platform.
- Hard question rule: when a story raises an obvious engineering or compliance question, the lesson answers it. Examples: how a 10-minute promise survives a stockout, what worker classification changes in app design, what batching does to food quality and rider pay.

## Selection gates

Five gates before scoring.

1. It happened. A launch, a published engineering post with a mechanism, a regulation taking effect, a store network change, a hiring program with numbers. Conference talk without a development does not pass.
2. New mechanism, or a new result on a known mechanism. A new instance of a known format does not pass on its own.
3. A named system, company, or product a reader can study now.
4. Fresh event within about seven days for news, or a primary engineering post the blog has not covered for the Learn lane. Engineering posts age slower than news, so the Learn lane accepts older primary posts with real mechanics.
5. Numbers with terms. Delivery times with distance and cost context. Store counts with city counts. Pay figures with engaged-time or logged-in-time bases.

Scorecard for gate survivors, 90 points: teaches a mechanism ×4, engineering depth ×4, real numbers ×4, reader relevance for builders ×4, freshness ×2, each scored 1 to 5. Only 40 and above runs as a story. Below 40, the slot goes to a Learn piece.

Every candidate appears in the audit report with its decision visible. The edition carries only stories at or above the cutoff. Three stories is a ceiling, not a target.

## Lanes

- Dispatch and routing: assignment, batching, routing, arrival-time prediction, marketplace balance.
- Fulfillment: dark stores, picking, packing, inventory, assortment, forecasting, store placement.
- Networks: middle-mile, sortation, store fulfillment, same-day networks, provider platforms.
- People and rules: classification, minimum pay, safety, hiring, dark store staffing, licensing.
- Learn: one mechanism explained from primary sources, with a worked example and a diagram.

## In Short

A material new development on a covered story runs in an In Short section before Today's stories. The section opens with the line "Quick updates on stories covered in earlier editions." Each item carries a bold title, 80 to 100 words in simple language, one linked line to the earlier coverage, and a source link. A follow-up with no new mechanism and no new numbers is an audit-report watch item only.

## Cross-edition links

Every past-edition reference carries an inline link in bracket form at the point of relevance. One line, then the link. Verify each linked page returns 200 before handover.

## Title check before humanizer

Title leads with the day's searchable topics in reader words and carries the brand after them (for example "DoorDash dispatch reinforcement learning — Back to the Basics"), about 60 characters. The brand is a generic phrase, so the topic ranks and the brand compounds. Description keeps the "Mon D:" format and names each story and Learn piece in searchable terms, about 150 characters. The build enforces whole-word search titles at 60 characters or under and descriptions at 160 or under, ending at a word boundary; check the built title keeps the day's numbers (a pay rate, a store count) before handover, and add a hand-checked title to TITLE_OVERRIDES in site/build.py when the automatic title drops one.

## Humanizer pass

Run the 26-pattern check from the local humanizer skill on every prose piece before review. Keep every supported claim. Never invent facts to fill a gap. Final prose contains no em or en dashes. Template lines keep theirs.

## Handover and approvals

- Show the draft properly in full before approval, with flags attached.
- An approval covers only what Iftikar named. Silence leaves an item unapplied. A removal order removes a piece until he orders it restored as a material new development.
- Drafts stay in `drafts/`. The build reads only `content/editions/` and `content/posts/`. An approved edition moves to `content/editions/` on his publish word, then the site builds and the live page is verified.
- Verify file state with grep before confirming any removal or content change. Done means verified on the live page.
- Append every drafted story to `news-index.md` the same day. A reviewed draft counts as seen.
- Log every Learn concept in `concepts-log.md` the same day.

## Standing content rules

- Educational only. Every edition and post carries the disclaimer. Companies are examples, never endorsements. Nothing here recommends buying, selling, or holding any security, and nothing here is legal or employment advice.
- Disclaimer: "For educational purposes only. Nothing here is investment, legal, or employment advice. Company figures are labelled as company figures where they appear. AI-assisted content can contain mistakes. Check primary sources before acting on anything you read here."
- Unconfirmed stack claims never run as company facts. Where a teaching source mixes confirmed facts with common industry practice, the edition keeps the labels.
- Regulation stories state the jurisdiction, the effective date, and who must comply. Split legal readings print side by side with no verdict where authorities differ.
