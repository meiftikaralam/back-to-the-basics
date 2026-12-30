# Advisor brief, Dec 30, 2026 (private, never publishes)

## The day in one paragraph

Seattle completed its 2027 delivery pay schedule at $0.84 a mile two days before it takes effect, closing a watch item open since Dec 24. The engineering reading is the stronger half of the day: Uber tests failover capacity in production 2,000 times a month with live traffic, and Grab bounded the database fallback behind its merchant cache with priority classes and a token budget. In India, a Dec 30 price check showed shelf price leadership and final bill leadership sitting with different apps, on a market running at an estimated 9.6 million orders a day.

## What to learn today

Bounded fallback, in two forms. Uber's Muttloader concentrates live traffic onto fewer copies of a service to prove failover capacity before an outage does, with a health monitor that aborts on degradation; the October 2020 delivery order incident is the failure it answers. Grab's Merchant Data Service redesign bounds the fallback path itself: when the cache fails, database fallback spends from a token budget, background work is rejected first, and connection pools are isolated by priority. The shared principle: the backup path needs its own capacity limit, tested under load, or the failure moves to the backup. Failure modes to probe: stateful services Uber cannot test directly, noisy alerts aborting tests, and priority classes that nobody reclassifies as products change. Metrics that prove it: tests per month per critical service, services found short before peak, fallback rejection rate by class during an incident, and database load held inside budget as offered traffic rises.

## Questions to ask engineering leadership

- Reliability: which dispatch, order tracking, and pay services have carried failover load at peak traffic in a test, and which have only a capacity estimate? The weak answer names a drill date from last year.
- Fallback bounds: when the primary store, cache, or carrier fails, what limits the work that lands on the backup, and who set that limit? The weak answer is autoscaling with no admission control.
- Priority classes: which reads and jobs are protected during degradation, which are shed first, and when were those classes last reviewed? The weak answer is a class list nobody owns.
- Pay engine readiness: are all Jan 1, 2027 rate tables loaded and versioned, including Seattle at $0.48 a minute, $0.84 a mile, $5.54 an offer, and California Proposition 22 at $20.88 an engaged hour plus $0.38 a mile? The weak answer is a rate change scheduled as a code deploy.
- Pricing truth: does leadership track shelf price rank and final bill rank separately, by basket size? The weak answer quotes one average price comparison.
- Peak capacity: for the next peak day, which binds first in each zone, stock, pickers, or riders, and what is the measured headroom on each? The weak answer is a single orders-per-day number.

## Trade-off table

Bounded fallback against full service during failure. Admission control and priority shedding keep interactive work alive and protect the database; the cost is rejected background work and some failed reads that a bigger database might have served. The choice flips when the fallback target is cheap to scale and the shed work carries revenue, and flips back when the fallback target is shared, stateful, or slow to scale. Uber's version trades test risk in production against outage risk untested; Grab's trades completeness against survival.

## Numbers to carry into the room

- Seattle 2027, law effective Jan 1, 2027, city page checked Dec 30: $0.48 a minute, $0.84 a mile (up 5% from $0.80 in 2026), $5.54 an offer; greater of time plus miles, or per-offer. Legal counsel to confirm coverage.
- Uber Muttloader, company figures, engineering post Dec 3, 2026: about 2,000 production tests a month, close to 500 services, 39 critical services found short in late 2025, 125,000+ processor cores returned since 2025 across related initiatives.
- Grab Merchant Data Service, InfoQ summary Dec 28, 2026 of Grab post: three priority classes, token budget fallback, isolated pools. No latency or error numbers in the summary; primary post not opened.
- India quick commerce, Datum Intelligence estimate via Moneycontrol Dec 29, 2026: about 9.6 million orders a day in Dec 2026, average order value Rs 585 (about $6.50 at Rs 90), Blinkit about 41% of orders. Modelled, counting method unpublished.
- KartKalesh Dec 30, 2026 check, 30 items, 10 cities, one postal code each: Amazon Now shelf prices 1.5% above lowest, Flipkart Minutes 7.3% above; final bill at Rs 180 of goods Rs 193 both, Blinkit Rs 240; at Rs 400, Amazon Now Rs 416, Blinkit Rs 441. Fees from Aug-Dec 2026 reports.
- Shadowfax option pool increase approved Dec 30, 2026, 80.57% of valid votes in favour; new pool size not in the filing summary.
- Minus Zero shutdown Dec 29, 2026: about $3 million raised over five years, team of 20, Level 4 autonomy, acquisition fell through.

## Watch list

- Dec 31, 2026: Indonesia implementing rules for delivery platforms due; no issuance found Dec 30 morning Pacific. Confirmation is the final ministerial text with fee and income amounts.
- Dec 31, 2026: India New Year's Eve peak, projected over Rs 900 crore quick commerce and 16-17 million orders. Confirmation is reported actuals in early January.
- Jan 1, 2027: Seattle, California Proposition 22, Taiwan, Australia, and India e-commerce price rules take effect. Spain rider strike resumes Jan 1-2, 2027.
- Jan 8, 2027: New York City deactivation joint case plan due.
- Early 2027: FarEye listing price and dates after regulator review; Zepto listing window reported February to May 2027.

## Reading queue

- Uber Engineering, How Uber Validates Failover Resilience In Production, Dec 3, 2026: the production testing mechanism and its stateful limit. https://www.uber.com/us/en/blog/validating-production-failovers
- InfoQ, Grab Merchant Data Service redesign, Dec 28, 2026: priority classes and bounded fallback, pending the primary Grab post. https://www.infoq.com/news/2026/12/grab-merchant-data-resilience/
- City of Seattle, App-Based Worker Minimum Payment Ordinance page: the complete 2027 schedule. https://seattle.gov/laborstandards/ordinances/app-based-worker-ordinances/app-based-worker-minimum-payment-ordinance
