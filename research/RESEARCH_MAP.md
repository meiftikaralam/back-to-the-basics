# Research map

The topic taxonomy for this blog. Each edition story and Learn piece files under one lane. The open questions under each lane are the research queue.

## Lane 1: Dispatch and routing

Core mechanisms: rider and order assignment, batching, just-in-time assignment, logistic zones, vehicle routing with time windows, arrival-time prediction, supply incentives, marketplace balance.

Open questions:

- How do assignment systems trade delivery speed against batching efficiency in production, and who sets the trade-off weights?
- What does reinforcement learning add on top of a constraint optimizer, and what safeguards keep it inside latency and feasibility limits?
- How accurate are arrival-time models after the routing engine baseline, and how is error measured: mean error, late-tail error, or on-time rate?
- How do zones get drawn and redrawn as demand shifts across a city?

Primary sources: DoorDash dispatch posts, Swiggy Bytes assignment posts, Uber DeepETA, Instacart batching and routing write-ups.

## Lane 2: Fulfillment and dark stores

Core mechanisms: dark store placement and radius, serviceability checks, inventory locks at cart and payment, picking paths, packing budgets, assortment selection under shelf limits, demand forecasting by area and time window, replenishment.

Open questions:

- How is a dark store assortment chosen under a fixed shelf budget, and how often does it change?
- What does the 600-second delivery budget look like line by line, and where does it break first at peak?
- How do inventory locks prevent overselling without blocking honest carts?
- When does a second store join one order, and what does split fulfillment cost?

Primary sources: Swiggy Instamart assignment and routing posts, Zomato and Blinkit reporting, quick commerce system design write-ups with confirmed facts labelled.

## Lane 3: Networks and providers

Core mechanisms: store fulfillment, middle-mile network design under uncertainty, sortation, same-day delivery orchestration, third-party orchestration platforms, outsourced fulfillment.

Open questions:

- How does a retailer decide which store or fulfillment center serves an order, and how are scheduled and unscheduled items combined?
- What does network design under uncertainty buy in practice: savings, resilience, or both?
- Where does a provider platform beat a built system: carrier breadth, implementation time, per-order cost?

Primary sources: Amazon Science middle-mile posts, Walmart Global Tech delivery posts, Locus, FarEye, Bringg, Onfleet, ShipBob.

## Lane 4: People, regulation, and hiring

Core mechanisms: worker classification tests, minimum pay for engaged time, algorithmic management disclosure, rider safety and insurance, dark store staffing models, festive and peak hiring.

Open questions:

- What changes in app design when a jurisdiction presumes employment: login rules, shift offers, pay calculation, deactivation process?
- How is minimum pay computed from platform data, and which time counts: logged-in time or engaged time?
- What does a dark store crew look like by role and shift, and how does pay progress from picker to store manager?
- Which cities gain stores and which lose them, and what demand density separates the two?

Primary sources: EU Platform Work Directive transposition reporting, United States Department of Labor classification rule, New York City minimum pay rules, India gig worker codes and state laws, company hiring announcements.

## Lane 5: Learn, the mechanism library

One mechanism per piece, from primary sources, with a worked example. The queue:

1. The vehicle routing problem with time windows, in plain words.
2. Bipartite matching against mixed-integer programming for assignment.
3. Ruin-and-recreate routing heuristics.
4. Arrival-time prediction as routing baseline plus learned correction.
5. Logistic zones and spatial indexing with H3 hexagons and geohashes.
6. Just-in-time assignment and prep-time prediction.
7. Batching economics: cost saved against minutes added.
8. The dark store time budget, second by second.
9. Assortment as a knapsack problem under shelf limits.
10. Inventory locks: soft lock at cart, hard lock at payment.
11. Demand forecasting signals for one small store.
12. Serviceability: how an app decides it can serve an address.
13. Supply incentives and peak pay as a control lever.
14. Middle-mile network design under uncertainty.
15. Worker classification tests and what each one asks of the app.
16. Minimum pay arithmetic: engaged time, logged-in time, tips, and expenses.
17. Proof of delivery and exception handling at the door.
18. Cold chain handling inside a 10-minute promise.
19. Split fulfillment across two dark stores.
20. Reading an engineering blog claim: confirmed fact against common practice.
