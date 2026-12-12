# Daily routine

The daily research and drafting routine for Back to the Basics. It mirrors the islamicfintech.org daily job, adapted for engineering sources.

## Schedule

Daily, morning Pacific Time. The run produces a draft edition and an audit report for Iftikar's review. Nothing publishes without his approval.

## Steps

1. Read `news-index.md` and `concepts-log.md`. Read the last three editions and drafts for the territory check.
2. Scan primary sources in `SOURCES.md`: Uber Engineering, DoorDash Engineering, Swiggy Bytes, Zomato and Blinkit updates, Instacart Tech, Amazon Science, Walmart Global Tech, Gojek, Grab, Delivery Hero, and the provider blogs (Locus, FarEye, Bringg, Onfleet, Shipsy, LogiNext, ShipBob, Shiprocket, Delhivery).
3. Scan regulation and hiring sources: classification and minimum pay developments, dark store licensing, company hiring announcements, store network changes.
3a. Run the LinkedIn lane from `research/LINKEDIN_LANE.md`: public posts, Pulse articles, and company pages through the public web index. Label each item by source type. Cross-check numbers before use. Login-walled items use the public snippet with the limit named.
4. Build the candidate list. Record every candidate, including marginal ones.
5. No filtering (TLDR rule, Dec 12, 2026). Everything relevant runs, grouped by topic. Drop only duplicates and already-covered items with nothing new.
6. Check each selected story against the company's own blog and releases. Upgrade to the primary source where one exists. Label company figures.
7. Foot every figure. Recompute derived numbers. State percentage bases. Give non-USD amounts a USD anchor at one stated rate per story.
8. Draft in the story-style template (TEMPLATE.md): each item a short flowing news story with bridge sentences, the reason called out plainly, terms explained where they appear, and never relating news to "our platform" or "we". No bullet lists, no bold labels. Explain good engineering detail in simple words inside the flow when a source carries it. Whole edition reads in 3 to 5 minutes. The Dec 12, 2026 edition is the style sample.
9. Title check before the humanizer pass. Title leads with the day's searchable topics and carries "Back to the Basics" after them. Description keeps the "Mon D:" format.
10. Run the reader test as an engineer new to delivery systems. Spell out acronyms. Identify every company and place. Fix every gap.
11. Run the humanizer 26-pattern check. Apply fixes.
12. Second re-read. Record it in the audit report.
13. Append every drafted story to `news-index.md` and every Learn concept to `concepts-log.md`, the same day.
14. Save the draft in `drafts/YYYY-MM-DD.md`. Build the advisor brief from `research/ADVISOR_BRIEF.md` and save it in `drafts/YYYY-MM-DD-advisor-brief.md`. The brief is private and never publishes. Deliver the full draft, the audit report, and the advisor brief together. Flags attach to the draft. Summary flags alone are not the handover.

## Publish, on approval only

1. Move the approved edition to `content/editions/YYYY-MM-DD.md`.
2. Run `python3 site/build.py`.
3. Verify the live page returns 200 and the diagrams and links render, in a real browser at mobile width.
4. Mark the edition published in `news-index.md` with the deploy reference.

## Guard

The build reads only `content/editions/` and `content/posts/`. Drafts never enter those folders before approval. Before any deploy that is not an approved-edition publish, confirm no unapproved file sits in `content/editions/`, deploy, and verify the draft URL still returns 404.
