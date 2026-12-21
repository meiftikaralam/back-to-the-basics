# Advisor brief, Dec 21, 2026 (private, never publishes)

## The day in one paragraph

Compliance is moving into the catalog, the vehicle record, and the pricing engine at the same time. Maharashtra proposes transport registration and a real-time portal for delivery bikes, India's child rights body wants e-commerce inside child-safety rules, power banks stayed listed after a licence cancellation, and New York City's personalised pricing ban survives a state veto. The engineering item of the day is DoorDash splitting ETA prediction from the promise decision. Leadership should care because each rule lands as a system check with a record, and the records are what regulators will ask for.

## What to learn today

DoorDash ETA windows, primary engineering post Dec 18, 2026 with a CIKM 2026 paper. Problem: a single predicted duration hides risk, so fixed windows waste width on predictable orders and miss on uncertain ones. Approach: a base model predicts a duration distribution, a decision layer spends a fixed average window-width budget to maximise on-time accuracy under a severe-lateness constraint, with window width forced to rise with uncertainty. Trade-off: average window rose 2.6 percent for 2.9 percent better on-time accuracy and 1.7 percent less severe lateness in two online tests, company figures. Failure mode: an unconstrained optimiser narrows windows for the most uncertain orders because width there buys little accuracy, which DoorDash caught and banned by policy. Metric that proves it: on-time accuracy and severe lateness at a fixed window budget, plus uncertainty quality, the correlation between predicted uncertainty and actual error, 0.246 to 0.306 in their ablation, company figures.

## Questions to ask engineering leadership

- Promise: is the customer promise a model output or a separate decision with an owner, a budget, and a severe-lateness constraint, and how fast can that decision change without retraining?
- Catalog safety: when a regulator cancels a product licence, how many hours until every affected model and batch is blocked in every store, and who owns that stop switch?
- Vehicle compliance: if delivery bikes need transport registration, does assignment check registration, fitness, and fee status per order, and what happens to rider supply on day one?
- Age assurance: for restricted items, where does the age check run, account, checkout, or doorstep, and what evidence does the order record keep?
- Pricing: can the pricing system prove, per order and per place, which personal data set the price and which local rule applied?
- Carrier cost: do rate tables carry effective dates and zone checks, with a test parcel priced across each carrier change?
- Food timing: for restaurant delivery, what is rider wait time at pickup at the 90th percentile, and who pays for that wait?

## Trade-off table

Wide windows for all orders gain on-time accuracy and cost trust, since a wide window tells the customer little. Narrow windows for all orders gain precision and cost severe lateness on uncertain orders. Width allocated by uncertainty gains both, at the cost of a distribution model and a policy layer to govern. The choice flips when uncertainty estimates are poorly calibrated, because width then goes to the wrong orders. DoorDash's guardrail, width must rise with uncertainty, is the condition that keeps the allocation honest.

## Numbers to carry into the room

- DoorDash on-time accuracy up 2.9 percent, severe lateness down 1.7 percent, average window up 2.6 percent, two online A/B tests against its reference system, company figures.
- Maharashtra draft: daily authorisation fee from rider earnings, welfare surcharge up to 2 percent of base fare, 80 to 85 objections received, proposal not law, as reported Dec 18, 2026.
- NCPCR draft suggestions close January 20, 2027, no commerce draft yet, reported Dec 19, 2026.
- Ambrane: about 480 models affected, licence cancelled from December 4, 2026, listings still live December 21, one publication's check.
- New York City pricing ban effective December 12, 2027 as reported, state ban vetoed December 19, 2026, penalties in the vetoed bill up to $20,000 per repeat violation.
- UPS from December 21, 2026: ground residential surcharge $7.10, residential delivery area $7.15, stacked $14.25 a parcel before base and fuel, list amounts. FedEx changes January 4, 2027.
- Bernstein: industry dark store additions about 600 to 700 in the September 2026 quarter from about 900, analyst figures.

## Watch list

- New York City Delivery Protection Act signature, mayor has 30 days from December 17, 2026, still pending December 20. Signing starts the 360-day licensing clock.
- Maharashtra final bike taxi rules, expected within a couple of months of December 18, 2026 per officials. Notification closes the proposal question.
- NCPCR consultation closes January 20, 2027. A commerce-specific draft would confirm scope.
- Australia review of Uber and Delivery Hero, submissions to December 23, 2026.
- DoorDash answers to lawmakers on the Instacart deal due January 5, 2027.
- Pay floors January 1, 2027 in Australia and California, covered Dec 20. Legal counsel must confirm coverage and rates per platform.

## Reading queue

- DoorDash ETA windows post, Dec 18, 2026, for the prediction and promise split.
- Economic Times Maharashtra yellow plates report, Dec 19, 2026, for the vehicle record and portal design.
- Storyboard18 Ambrane listings check, Dec 21, 2026, for catalog stop-switch gaps.
