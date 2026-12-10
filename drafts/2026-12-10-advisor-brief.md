# Advisor brief — Thursday, December 10, 2026

Private working material for Iftikar. This brief never publishes.

## The day in one paragraph

Dispatch systems are moving from fixed objective weights toward objectives that adapt by store, zone, and hour, with a production optimizer still owning feasibility. DoorDash published the clearest production account of this pattern in October 2026: reinforcement learning picks one multiplier from a small set, and the optimizer builds the routes. In India, reported Instamart restructuring and smaller-city exits show the other side of the same system: dark store economics bind where order density inside a 2 kilometre radius cannot carry rent, staff, and rider cost. Leadership conversations this week should connect the two: adaptive dispatch only pays where store density and assortment already hold.

## What to learn today: the alignment layer pattern

The mechanism: keep the constraint optimizer. Add a learning policy above it that selects objective weights from a small, bounded set. Learn from delayed operational outcomes: delivery duration, courier active time, courier wait time.

Why the pattern is strong:

- Feasibility, latency, and safety rules stay in one auditable place.
- The action space is tiny, five multipliers in the DoorDash account, so behavior stays inspectable and rollback is trivial.
- Local adaptation captures what global weights miss: dinner peaks, store prep behavior, neighborhood road patterns.

Failure modes to probe:

- Delayed feedback: outcomes arrive minutes to hours later, and the policy can chase yesterday's peak.
- Objective leakage: the dial improves duration while quietly raising cost per order or rider wait. Every gain needs its paired loss metric.
- Cold start in new zones: no outcome history means the policy starts at a default and must earn its way out with bounded exploration.
- Interaction with incentives: peak pay changes supply, supply changes batching, batching changes duration. DoorDash's joint optimization work treats peak pay and batch rate as one decision for this reason.

Metrics that prove it works: delivery duration at the median and the 90th percentile, batch rate, courier wait at store, courier active time share, cost per delivery, each split by zone and hour, with a holdout set of zones on fixed weights.

## Questions to ask engineering leadership

1. Dispatch objectives: which weights does the assignment optimizer carry today, who owns them, and how often do they change by zone and hour? Weak answer to watch for: one global setting tuned by intuition, with no zone-level outcome reporting.
2. Batching guardrails: what is the maximum added minutes a batch may impose on the first customer, and how is that enforced in the optimizer? Metric: added duration for first drop in a batch, at the 90th percentile.
3. Arrival-time accuracy: is ETA a routing baseline with a learned correction, and which error matters: mean error, late-tail error, or on-time rate against the promise shown to the customer?
4. Store time budget: what are pick and pack time and handover wait at the 90th percentile by store, and which stores miss first at peak? Weak answer: averages only, with no store-level tail.
5. Assortment: how is each dark store assortment chosen under its shelf limit, how often does it change, and what are stockout and substitution rates by store?
6. Inventory integrity: how are oversells prevented at cart and at payment, and what happens to the promise when prevention fails?
7. Classification readiness: for each operating jurisdiction, which classification test applies, which time base does pay use, and what data must the platform retain for regulators? This question needs legal counsel confirmation before leadership acts on any answer.
8. Provider boundary: which parts of dispatch, routing, and tracking are built, which are bought, and what per-order cost and exit cost attach to each bought part?

## Trade-off table: batching against speed

Option A, speed-first assignment: shorter customer waits, more separate trips, higher cost per delivery, better fit for tight promises and thin rider supply.

Option B, batching-first assignment: fewer rider minutes per order, longer waits for first drops, better fit for dense zones with slack in the promise.

The condition that flips the choice: rider supply against open orders in the zone, measured in the same five-minute window. Adaptive weights exist to make this flip locally and repeatedly instead of once per quarter.

## Numbers to carry into the room

- DoorDash reinforcement learning action set: five multipliers, 0.8 to 1.2, applied at store level. Source: DoorDash Engineering, primary post, October 21, 2026.
- DoorDash joint optimization scope: nearly half a million geo and time units in the supply and assignment decision. Source: DoorDash Engineering, primary post, May 21, 2026.
- Dark store time budget: about 60 seconds digital, about 120 seconds pick and pack, about 60 seconds handover, about 360 seconds riding. Source: teaching sources consistent with operator reporting. Label: modeled budget, verify against client store data before use.
- Store radius from the budget: roughly 2 kilometres at city riding speeds. Source: derived from the budget and reported operator convergence. Label: derived figure.
- Instamart restructuring: about 340 corporate roles, reported, company declined to comment in the reporting. Adjusted EBITDA loss of Rs 895 crore in Q2 FY27, about $100 million at roughly Rs 90 to the dollar, reported from company results coverage. Label: reported figures.
- Dark store counts differ across December 2026 sources: Blinkit between about 2,600 and 2,750, Instamart about 1,240 to 1,300, Zepto about 1,140 to 1,390. Label: third-party counts with different dates. Do not carry a single count into a leadership room without its date and source.
- Regulation dates: EU Platform Work Directive national transposition due December 2, 2026. United States Department of Labor classification rule effective January 22, 2027. India labour codes including the Code on Social Security brought into effect November 2025, per ministry reporting. Label: verify with counsel and primary gazette sources before acting.

## Watch list

- Instamart smaller-city exits: city names and store counts would confirm the density thesis. Watch company reporting and LinkedIn leadership posts.
- DoorDash dispatch follow-ups: any published duration or cost deltas from the reinforcement learning layer, with holdout design stated.
- Swiggy Bytes Instamart series: further parts on routing, serviceability, or arrival-time models.
- EU member state transpositions through 2027: algorithmic management disclosure duties are the engineering-relevant part.
- Amazon last-mile research talks: the November 12, 2026 City College of New York seminar by Chinmoy Mohapatra suggests a public talk track on jurisdiction, demand, and capacity planning worth following.

## Reading queue

1. DoorDash, Aligning Dispatch to Reality. Informs the adaptive objectives decision.
2. DoorDash, Supercharging logistics through causal ML and joint optimization. Informs the peak pay and batch rate decision.
3. Swiggy Bytes, Assignment and Routing Optimization for Instamart, Parts I and II. Informs zone design and just-in-time assignment.
4. Uber, DeepETA. Informs the arrival-time architecture decision.
5. Amazon Science, middle-mile network design under uncertainty. Informs network planning under demand movement.
