# 2025 candidates — backfill sweep

Researched December 2026 for the monthly backfill editions (see PLAN.md).
Scope: developments published or launched in calendar year 2025, across
dispatch and routing, dark stores and fulfillment, payments and checkout,
AI agents and ML in operations, delivery service providers, and
regulation, compliance, and hiring.

Method: four research passes over primary sources first (Uber, DoorDash,
Swiggy Bytes, Instacart, Amazon Science, Walmart Global Tech, Delivery
Hero, Grab, company shareholder letters and press releases, government
and regulator pages, provider releases). Every URL below was copied
verbatim from a page opened during the sweep or from a search result's
full-URL list. Company figures are labelled as company figures. Reported
figures are labelled as reported. Two verification limits apply across
the sweep: some primary pages were read through search-indexed text
after a tool rate limit, and those items say so; three items need
page-level number extraction before drafting (DoorDash Geo-Grid-Cache
Table 1, Amazon DeepFleet metric values, Delivery Hero Bmart tail
figures).

## Gates and scorecard, as applied

Five gates from WRITING_RULES.md, read for backfill: (1) it happened in
2025 — a launch, a published post with a mechanism, a rule taking
effect, a network change, a hiring program with numbers; (2) new
mechanism or new result on a known mechanism; (3) named system,
company, or product a reader can study now; (4) primary material the
blog has not covered (the Learn lane accepts older primary posts);
(5) numbers with terms.

Scorecard: teaches a mechanism, engineering depth, real numbers, and
reader relevance for builders, each 1 to 5 at weight 4, plus freshness
1 to 5 at weight 2. The weights as written sum to a maximum of 90.
Freshness here scores how live the mechanism still is in December 2026
and how late in 2025 it landed. Cutoff 40, as written. Territory check:
the Dec 10, 2026 edition covered DoorDash reinforcement-learning
dispatch, Swiggy Instamart assignment, the dark store time budget, and
worker classification basics. Candidates that repeat that ground are
flagged and need a bracket link to the Dec 10 edition with only the new
mechanism explained.

## Shortlist: the seven strongest 2025 stories

1. **DoorDash anomaly detection platform (Sep 15, 2025) — 88.** Daily
   batch system that finds fraud trends as collections of users:
   hundreds of millions of segments, 28-day z-score test, clustering
   into 20 to 60 investigable clusters a day. Time-to-detect fell from
   over 100 days to under 3 days (company figures). Primary post
   opened and verified in this sweep.
2. **DoorDash Geo-Grid-Cache (Mar 25, 2025) — 84.** Precomputed
   H3 cell-to-cell travel times replacing live routing calls over
   100 ms; about 6 billion estimates precomputed (company figures).
   Exact accuracy cells need extraction from the post's Table 1.
3. **Amazon Wellspring and SCOT forecasting (Jun 11, 2025) — 84.**
   Generative-AI mapping of entrances, parking, and mailrooms: 2.8
   million apartment addresses mapped to buildings, parking identified
   at 4 million addresses; forecast improvements of 10% national and
   20% regional for deal events (company figures).
4. **Blinkit inventory ownership shift (Oct 16, 2025) — 84.** From
   marketplace commission to owning stock: about 80% of net order
   value on own inventory in Q2 FY26, net order value Rs 11,679 crore
   up 137% year on year (company figures via shareholder letter
   reporting). Pull the Eternal letter itself before drafting.
5. **New York City minimum pay (Apr 1, 2025; grocery expansion Sep
   2025) — 84.** $21.44 per hour before tips (official, DCWP), built
   on connected time and trip time with a 60/40 utilisation model.
   The clearest 2025 example of a pay formula becoming app design.
6. **India Labour Codes in force (Nov 21, 2025) — 84.** Gig and
   platform workers defined in the Code on Social Security;
   aggregator contribution 1 to 2% of annual turnover capped at 5%
   of amounts paid to workers (statutory formula). Central rules and
   schemes still to be framed after commencement.
7. **Instacart in ChatGPT with Instant Checkout (Dec 8, 2025) — 82.**
   Agent-built carts from real-time local inventory, payment inside
   the chat through the Agentic Commerce Protocol and Stripe, then
   shopper assignment as usual. Scale claimed: 1,800 retailers,
   nearly 100,000 stores (company figures).

First alternates: Uber reinforcement learning for marketplace balance
(Jul 2, 2025, 84; territory-adjacent to the Dec 10 DoorDash RL story,
runs with a bracket link and only the value-function mechanism new);
Karnataka gig-worker ordinance and bill (May to Aug 2025, 82);
Delivery Hero Bmart OMS (Jul 16, 2025, 80); Delhivery Ecom Express
rationalization (Jul 18, 2025, 80).

## Month map, January to December 2025

Each month: up to three stories at 40 or above, plus one Learn piece.
Scores in brackets. Gate-failed items appear as Learn or watch items
with reasons.

- **January:** Seattle deactivation rights ordinance (72); Netherlands
  DBA enforcement restart (54); Shadowfax buys CriticaLog (48).
  Learn: the deactivation state machine — reason codes, evidence
  packets, appeal queues.
- **February:** India Budget gig-worker steps — e-Shram registration,
  identity cards, PM-JAY health cover (part of the Labour Codes
  candidate, scored there). Onfleet Courier Suite is gate-failed on
  numbers and runs as Learn: courier pricing tables and vehicle-type
  routing. Thin month; Learn-led is honest here.
- **March:** DoorDash Geo-Grid-Cache (84); Massachusetts Uber/Lyft
  benefit steps — $33.48 per engaged hour, cross-platform health
  pooling (78). Learn: DispatchTrack DT Agent (gate-failed on
  outcomes) — what an operations agent needs before it can act.
- **April:** New York City $21.44 minimum pay (84); Bringg Dynamic
  Delivery Slots (66). Shipsy and Aramex same-day agreement is a
  watch item: trial stage, no outcome numbers.
- **May:** Karnataka gig-worker ordinance (82); Swiggy Instamart
  record dark-store build-out (74); DispatchTrack Driver AI (62).
  Learn: the DOL enforcement bulletin (gate-failed on numbers) —
  classification facts a dispatch system creates.
- **June:** Amazon Wellspring and SCOT (84); ShipBob Zone Skipping
  (70); Amazon Now India launch (68); BigBasket BB Now food from
  dark stores (66); Delhivery Direct (62). Learn: Amsterdam dark-store
  zoning (gate-failed on numbers) — site selection as a zoning
  eligibility system.
- **July:** Uber RL marketplace balance (84, territory flag); Delivery
  Hero Bmart OMS (80); Delhivery Ecom Express completion (80);
  Bihar gig-worker Act (66); Delhivery Lucknow hub (62). Learn: Grab
  DispatchGym (gate-failed on production numbers) — testing dispatch
  policies off production.
- **August:** Amazon perishable groceries in Same-Day Delivery (78);
  Amazon DeepFleet (76); India festive capacity programs begin (70);
  Walmart store-fulfilled delivery growth (70); Uber airport
  forecasting (68); ShipBob FTZ warehouses (66).
- **September:** DoorDash anomaly detection (88); festive rider
  incentives in quick commerce (70, with August hiring); DoorDash
  Dyneti card scanning (68, vendor-reported).
- **October:** Blinkit inventory ownership (84); Locus acquired by
  Ingka Group (68); Swiggy AI support agent (64, vendor case study).
  Ireland's Platform Work Directive consultation is a watch item:
  no duty in force in 2025.
- **November:** India Labour Codes in force (84). Delhivery's Q2 FY26
  disclosure (Nov 5) carries the Ecom Express numbers; the story
  itself sits in July, its completion month, with the November
  disclosure as the numbers source. Learn: minimum-pay arithmetic
  across NYC, Massachusetts, and Karnataka fee bases.
- **December:** Instacart in ChatGPT (82); Zepto FY25 economics
  disclosure (74, reported figures); Walmart AI delivery network
  (70); Flipkart Minutes city expansion (66); UK Employment Rights
  Act Royal Assent (62, duties phased, split reading required).
  Learn: DoorDash Logistics Console storm-mode ETA pads
  (gate-failed on measured results).

## Full candidate table

Scores read teach / depth / numbers / relevance / freshness, then the
weighted total. Gate results name the failed gate where one fails.

### Dispatch, routing, ETA, and AI agents in operations

| Candidate | Date | Gates | Score | Mechanism and numbers (bases labelled) | Source |
|---|---|---|---|---|---|
| DoorDash Geo-Grid-Cache | Mar 25, 2025 | Pass all | 5/5/4/5/4 = 84 | H3 cell-to-cell travel times precomputed offline replace live routing calls that typically exceeded 100 ms. About 6 billion estimates across three resolutions; 10x generation speedup reported (company figures). Exact deviation and latency cells sit in the post's Table 1 and need extraction before drafting. | https://careersatdoordash.com/blog/doordash-fast-travel-estimates/ |
| Delivery Hero Bmart OMS | Jul 16, 2025 | Pass all | 5/4/5/4/4 = 80 | Order-flow control spreads scheduled orders into idle periods; dynamic ready-for-pickup estimation dispatches riders to arrive as packing finishes. Outbound processing 11.6 to 9.4 minutes; ready-time error down 35.7% (4.9 to 3.15 minutes, standard deviation); rider wait down over 86% (0.75 to 0.1 minutes); waits over 5 minutes 5.9% to 0.4% (company figures, pilot locations, sample sizes not stated). | https://deliveryhero.jobs/blog/optimizing-outbound-operations-through-bmart-oms-order-management/ |
| Uber RL marketplace balance | Jul 2, 2025 | Pass all; territory flag vs Dec 10 DoorDash RL story | 5/5/4/5/4 = 84 | Matching modelled as an infinite-horizon decision process; a learned value function feeds the production ranking metric, so a match is judged partly on where it leaves the driver. Global switchback experiments: driver earnings up 0.52%, rider cancellations down 2.2%; deployed in over 400 cities (company figures). | https://www.uber.com/bd/en/blog/reinforcement-learning-for-modeling-marketplace-balance/ |
| Grab DispatchGym | Jul 7, 2025 | Fail gate 5: no production outcome numbers | Learn | Research framework: dispatch simulator plus RL module plus Gymnasium API; contextual bandits auto-tune dispatch hyperparameters. Directional simulator, explicitly not exact. Strong Learn piece on testing policies off production. | http://engineering.grab.com/techblog_-dispatchgym |
| Amazon Wellspring + SCOT | Jun 11, 2025 | Pass all | 5/4/5/5/4 = 84 | Wellspring fuses satellite imagery, road networks, building footprints, instructions, and delivery photos to identify entrances, parking, and mailrooms. Over 2.8 million apartment addresses mapped across 14,000+ complexes; parking at 4 million addresses. Forecasting model: 10% improvement in long-term national deal-event forecasts, 20% regional (company figures, baseline method not disclosed). | https://www.aboutamazon.com/news/operations/amazon-ai-innovations-delivery-forecasting-robotics |
| Amazon DeepFleet | Aug 11, 2025 | Pass all | 5/5/3/4/4 = 76 | Four foundation models predict robot fleet traffic and congestion in fulfillment centers and help assign robot tasks. Amazon reports 10% improvement in robot travel efficiency (company figure, baseline not disclosed). Fleet context: over one million robots in 300+ facilities. Exact metric values need extraction from the primary post. | https://www.amazon.science/blog/amazon-builds-first-foundation-model-for-multirobot-coordination |
| Uber airport forecasting | Aug 19, 2025 | Pass all | 4/4/3/4/4 = 68 | Three airport models: time-to-request trained directly on actual waits, earnings-per-hour as a distribution, driver-deficit forecasting to summon supply. Airports are 15% of Uber global mobility gross bookings; +30% absolute precision on short waits of 0 to 15 minutes (company figures, starting precision not stated). | https://www.uber.com/cr/en/blog/forecasting-models-to-improve-availability-at-airports |
| Delivery Hero Last Stop | Aug 14, 2025 | Fail gate 5: 2 km claim has no success rate | Learn/brief | Rider drops a pin for where the session should end; assignment tries to end the last order near it. Last order lands usually within 2 km in the vast majority of cases (company figure, no rate published). | https://www.deliveryhero.com/newsroom/delivery-hero-launches-last-stop-feature-to-give-riders-control-over-how-their-session-ends/ |
| DoorDash Dot + Autonomous Delivery Platform | Sep 30, 2025 | Pass all | 5/4/3/5/4 = 76 | In-house delivery robot plus a platform that matches each order to Dasher, robot, drone, or sidewalk robot. Dot carries 30 lbs, up to 20 mph (company figures). Platform matching results not yet quantified; early rollout. | https://careersatdoordash.com/blog/doordash-engineering-autonomy-for-local-commerce-dot-and-autonomous-delivery-platform/ |
| Swiggy AI support agent | Oct 21, 2025 | Pass, vendor-framed | 4/4/3/3/4 = 64 | Graph-based agent platform with hybrid routing to specialist agents, mandatory live tool calls, CRM action triggers for refunds, human handover. Targets stated: p99 latency under 500 ms, quality above 99% (vendor case study figures; handover rates not published). | https://www.databricks.com/blog/redefining-customer-support-swiggys-enterprise-scale-ai-agent-built-databricks |
| Walmart AI delivery network | Dec 8, 2025 | Pass, numbers thin | 5/3/2/5/5 = 70 | Fulfillment Engine picks the node per order; specialized agents make routing, driver assignment, density, and timing micro-decisions and rebalance mid-route; Dynamic Delivery Window refreshes ETAs to the minute. Some customers saw windows under 30 minutes (company figure, no accuracy base). Primary post opened in this sweep. | https://tech.walmart.com/content/walmart-global-tech/en_us/blog/post/inside-the-ai-network-orchestrating-walmarts-fastest-holiday-deliveries-yet.html |
| DoorDash Logistics Console | Dec 3, 2025 | Fail gate 5: no measured ETA lift | Learn | Replaces ad-hoc ETA adjustment uploads with validated, tracked changes; storm mode computes per-area ETA pads in real time from supply-demand ratio and distance. Mechanism concrete, results qualitative. | https://careersatdoordash.com/blog/part-4-doordash-2025-summer-intern-projects/ |

### Dark stores, fulfillment, payments, and checkout

| Candidate | Date | Gates | Score | Mechanism and numbers | Source |
|---|---|---|---|---|---|
| Blinkit inventory ownership | Oct 16, 2025 | Pass all | 5/4/5/5/4 = 84 | Marketplace commission model replaced by owned inventory: Blinkit buys stock, holds it in dark stores and warehouses, controls price and assortment. About 80% of net order value on own inventory in Q2 FY26; NOV Rs 11,679 crore, +137% year on year; store target 2,100 by Dec 2025 (company figures via shareholder-letter reporting; pull the letter before drafting). Q1 FY26 context: 1,544 stores, average order value Rs 669. | https://www.newspointapp.com/english/trending/eternal-q2-profit-tanks-63-yoy-to-inr-65-cr-revenue-up-183-yoy-inc42/articleshow/14504820c21de9af29973f37707c396770849730 |
| Swiggy Instamart build-out | May 9, 2025 | Pass all | 4/3/5/5/3 = 74 | Record one-quarter build: 316 dark stores added in Q4 FY25 (+45% quarter on quarter), 1,000+ stores across 124 cities, active area 4 million sq ft (+62%). GOV Rs 4,670 crore +101% year on year; average order value Rs 527; contribution margin -5.6% (company figures, exchange-filed release). Megapod sizes need verification against an earlier shareholder letter. | https://www.swiggy.com/corporate/wp-content/uploads/2025/06/Covering-Letter_Press-Release.pdf |
| Zepto FY25 disclosure | Dec 29, 2025 | Pass as economics story; gate 2 marginal, no new system disclosed | 4/2/5/5/5 = 74 | Capacity-planning lesson in disclosed numbers: FY25 revenue Rs 9,668.8 crore (+129%), net loss Rs 3,367.3 crore (+177%); 1,100 to 1,200 dark stores at Sep 2025 against Blinkit's 1,800+ (reported from filings accessed by MediaNama; store counts reported ranges). Zepto publishes little primary engineering detail; label every claim. | https://www.medianama.com/2025/12/223-zepto-files-rs-11000-crore-ipo-with-sebi/ |
| Flipkart Minutes expansion | Dec 11, 2025 | Pass, numbers partial | 4/3/3/4/5 = 66 | 30+ new cities in 2025 with real-time inventory planning, AI demand forecasting, automated dark-store operations, city-specific assortment. Orders 16x in H2 2025 with base not disclosed; 53 million unique visitors; 10 million+ electric-vehicle deliveries (company figures). Store count about 500 is reported, not in the release. | https://vmpl.scnwire.com/2025/12/flipkart-minutes-sees-16x-y-o-y-growth.html |
| BigBasket BB Now | Jun 11, 2025 | Pass all | 4/3/4/4/3 = 66 | Slotted service merged into 10-minute BB Now; same dark stores deliver ready-to-eat food, so planned baskets and immediate food orders compete for picking capacity. About 700 stores, target 1,000 to 1,200 by end of 2025; food pilot to 40 stores by end of July 2025 (company statements to Reuters; target is a plan, not a confirmed count). | https://www.gadgets360.com/apps/news/bigbasket-launch-10-minute-food-delivery-across-india-march-2026-8641110 |
| Amazon Now India | Jun 13, 2025; Dec 2, 2025 statement | Pass all | 4/3/3/5/4 = 68 | Separate micro-fulfillment network for 10-minute delivery inside Amazon India: 3 Bengaluru pin codes at launch, free delivery over Rs 199; over 100 centres by Sep 2025 (reported); well over 300 by year end at two openings a day (company statement reported). No delivery-time distribution or margin disclosed. | https://yourstory.com/2025/06/amazon-enters-quick-commerce-with-amazon-now-pilot |
| Amazon perishables in Same-Day | Aug 13, 2025 | Pass all | 5/4/4/5/3 = 78 | Perishable groceries enter existing Same-Day sites with temperature-controlled handling and a six-point quality check; one cart mixes cold-chain and ambient items. Live in 1,000+ cities and towns, plan 2,300+ by end of 2025; Prime free over $25, else $2.99 (company figures). City counts are coverage, not site counts. | https://press.aboutamazon.com/2025/8/amazon-announces-major-grocery-expansion-tens-of-millions-of-prime-members-can-now-shop-perishable-groceries-alongside-the-rest-of-amazons-same-day-selection-with-fast-free-delivery |
| Walmart store-fulfilled delivery | Aug 21, 2025 | Pass all | 4/3/4/5/3 = 70 | Supercenters act as fulfillment nodes: store inventory, store picking, gig drivers. US eCommerce +26%; store-fulfilled delivery sales grew nearly 50%, about one-third of orders expedited (company figures). Conference statement: 94% of US households reachable in 3 hours or less. Pairs with the Dec 8 AI network post; bracket-link the two. | https://stock.walmart.com/_assets/_584724612834b84e661f0caf26ece998/walmart/db/938/9959/earnings_release/Earnings+Release+%28FY26+Q2%29.pdf |
| DoorDash + Klarna BNPL | Mar 20, 2025 | Fail gate 5: no volume or conversion numbers | Learn/brief | Pay in Full, Pay in 4, Pay Later at DoorDash checkout; credit decision moves to Klarna, order flow unchanged. Announcement only; no impact numbers disclosed. | https://www.klarna.com/international/press/doordash-partners-with-klarna-to-offer-us-customers-even-more-convenience |
| DoorDash anomaly detection | Sep 15, 2025 | Pass all | 5/5/5/5/4 = 88 | Daily batch over hundreds of millions of segments; 28-day moving-window z-score (6 standard deviations plus business-significance threshold); clustering into 20 to 60 clusters a day. Over 60% of new fraud trends found this way; time-to-detect from over 100 days to under 3 days; aggregation under 10 minutes with DuckDB; savings tens of millions a year (company figures; savings method not disclosed). Primary post opened and verified in this sweep. | https://careersatdoordash.com/blog/doordash-anomaly-detection-platform-to-catch-fraud-trends/ |
| DoorDash + Dyneti card scanning | Sep 9, 2025 | Pass, vendor-reported | 4/3/4/4/4 = 68 | Risk-flagged transactions ask for a physical card scan; deep-learning checks confirm a real card in hand. 97% of stolen-card fraud blocked; $15M+ annual savings; $50M incremental revenue (vendor-reported, not audited; no baseline rates disclosed). | https://www.marketplacerisk.com/post/using-smart-card-scanning-to-ease-consumer-frustration-at-checkout |
| Instacart in ChatGPT | Dec 8, 2025 | Pass all | 5/4/4/5/5 = 82 | Agent builds carts from real-time local inventory inside ChatGPT; Instant Checkout on the Agentic Commerce Protocol with Stripe payment; Instacart assigns the shopper. 1,800+ retailers, nearly 100,000 stores, 2 billion+ product instances (company figures). No conversion or payment success rates disclosed. | https://www.nasdaq.com/press-release/instacart-app-launches-openai-chatgpt-first-company-offer-new-instant-checkout-app |

### Delivery service providers and fulfillment platforms

| Candidate | Date | Gates | Score | Mechanism and numbers | Source |
|---|---|---|---|---|---|
| Shadowfax acquires CriticaLog | Jan 27, 2025 | Pass, low | 3/2/3/3/2 = 48 | Buys premium critical-logistics capability (healthcare, automotive, luxury, IT) instead of building it. CriticaLog claims 400+ client organisations; Shadowfax 2,500+ cities, 18,000 pincodes (company figures). No post-acquisition results in 2025 sources. | https://inc42.com/buzz/shadowfax-buys-logistics-startup-criticalog-to-expand-offerings/ |
| Onfleet Courier Suite | Feb 19, 2025 | Fail gate 5: no outcome numbers | Learn | Courier portal plus configurable pricing tables (distance, weight, flat rate, modifiers), service areas, SLAs; vehicle-type route optimization and a real-time Command Center followed in H1 2025. Feature descriptions only. | https://www.einpresswire.com/article/787779268/onfleet-launches-new-suite-of-solutions-designed-to-empower-couriers |
| DispatchTrack DT Agent | Mar 18, 2025 | Fail gate 5: no agent outcome numbers | Learn | AI assistant answers ETA and status questions, accepts address and instruction changes, escalates to humans with context. Platform claim of 1 million deliveries a day across 2,500+ customers (company figure); no deflection or first-attempt numbers at launch. | https://www.dispatchtrack.com/news/dt-agent |
| Shipsy × Aramex | Apr 14, 2025 | Watch item: agreement and trial stage, no results | — | Aramex adopts Shipsy AI routing for same-day delivery and time-slot promising; territory optimization at trial stage. No on-time or cost outcomes published. | https://www.taxtmi.com/tmi_blog_details?id=814527 |
| Bringg Dynamic Delivery Slots | Apr 22, 2025 | Pass, results thin | 5/4/2/4/3 = 66 | Capacity-aware delivery windows computed in-cart: real-time capacity, driver compliance attributes, service areas, SLAs, blackout periods to the hour; slots can be priced to shift demand. 79% of consumers will not buy again after a poor delivery experience (company-cited survey, base not stated). No customer outcome numbers. | https://www.prnewswire.com/news-releases/bringg-dynamic-delivery-slots-increases-cart-conversion-and-customer-loyalty-with-accurate-ecommerce-delivery-promises-302434948.html |
| DispatchTrack Driver AI | May 21, 2025 | Pass, results thin | 5/3/2/4/3 = 62 | 30-second audio briefings before each stop: access instructions, building layout, parking, traffic, order requirements, auto-played in the driver app. Targets last-50-feet failures route optimization cannot solve. No outcome percentages published (company release). | https://www.dispatchtrack.com/news/driver-ai |
| ShipBob Zone Skipping | Jun 12, 2025 | Pass, launch outcomes unpublished | 5/4/2/5/3 = 70 | Orders consolidated by destination region, line-hauled on ShipBob trucks past intermediate carrier zones, handed to a last-mile carrier inside the region. A 3PL becoming a middle-mile carrier. Inventory Placement Program figures (3.5 to 2.8 days transit, 13% savings) are secondary-reported company claims; verify on a primary ShipBob page before use. | https://www.shipbob.com/blog/zone-skipping/ |
| Delhivery Direct | Jun 20, 2025 | Pass, launch numbers thin | 4/3/3/4/3 = 62 | On-demand intracity app: pickup within 15 minutes, two-wheelers for parcels, larger vehicles for consignments, intercity to 18,800+ pincodes on the existing network (company figures). No Direct order volumes or unit economics at launch. | https://v3.delhivery.com/press-release/delhivery-launches-on-demand-intracity-shipping-with-delhivery-direct |
| Delhivery Ecom Express | Completed Jul 18, 2025; numbers Nov 5, 2025 | Pass all | 5/4/5/4/4 = 80 | Buys rival Ecom Express (99.87% for Rs 1,369 crore), stops its volume manifestation, keeps 7 of its facilities (1.3M sq ft), exits about 1.1M sq ft, removes about 85% of its corporate and support costs. Integration cost Rs 90 crore in Q2 FY26 against Rs 300 crore guidance; express volumes 246M, +32% year on year (company disclosures; growth mixes acquired volume, organic growth, and festive demand). | https://www.delhivery.com/uploads/2025/11/PressRelease_Q2FY26.pdf |
| Delhivery Lucknow hub | Jul 22, 2025 | Pass all | 4/3/4/3/3 = 62 | 100,000 sq ft gateway with two automated sortation systems, 1,300+ bin locations, 17,000+ shipment storage; 5,000 shipments per hour; 40% regional capacity increase with base not stated (company figures). | https://v3.delhivery.com/press-release/delhivery-launches-state-of-the-art-lucknow-hub |
| ShipBob FTZ + Fast-Track Receiving | Aug 8, 2025; Fall 2025 | Pass all | 4/3/4/4/3 = 66 | Foreign-Trade Zone warehouses defer or eliminate duties after de minimis suspension; onboarding in as little as one week into 60+ locations. Fast-Track Receiving: 1-day dock-to-stock SLA for qualifying merchants. Peak context: 20M+ orders last peak at 99.6% on-time shipping (company figures). | https://www.shipbob.com/release/fall-25/ |
| Locus acquired by Ingka | Oct 7, 2025 | Pass all | 4/3/3/5/4 = 68 | IKEA's owner buys its route-optimization provider outright and keeps it independent: owning the dispatch layer instead of renting it. Locus claims 350+ deployments in 30+ countries, 1.5B+ deliveries optimized, $320M+ customer savings (company lifetime claims, no base period or audit). Deal price undisclosed. | https://locus.sh/press-releases/ingka-group-acquires-locus/ |

### Regulation, compliance, and hiring

Legal points marked counsel check need confirmation before the blog
states them as settled law. Split readings print side by side.

| Candidate | Date | Gates | Score | Mechanism and numbers | Source |
|---|---|---|---|---|---|
| Seattle deactivation rights | Jan 1, 2025 | Pass all | 5/4/3/5/2 = 72 | Deactivation needs a written policy, evidence, notice, and an internal challenge procedure (90-day window). Systems need reason codes, evidence packets, appeal state machines, record retention. OLS enforces procedure only until Jun 1, 2027 (official). 14-day notice and 10-cent per-order fee need ordinance-text verification. | https://news.seattle.gov/2025/01/06/seattle-app-based-worker-deactivation-rights-ordinance-provides-new-worker-protections/ |
| Netherlands DBA enforcement | Jan 1, 2025 | Pass, reported sources | 4/3/3/3/2 = 54 | Enforcement moratorium on bogus self-employment ends; assessments can run from Jan 1, 2025 with a soft-landing year. Holistic classification assessment. VBAR presumption near 38 euros per hour is reported, not verified from bill text. Counsel check. | https://www.eversheds-sutherland.com/en/iraq/insights/netherlands-tax-blog-tax-developments-self-employed-persons |
| Massachusetts benefit steps | Mar 2025 | Pass all | 5/4/5/4/3 = 78 | Engaged-time pay floor $33.48 per hour in Jan 2025 (official AG presentation; exact day needs verification), two-week top-up logic, cross-platform health-stipend pooling between Uber and Lyft, sick leave 1 hour per 30 engaged hours up to 40 a year, accident insurance to $1 million. Settlement, not a general delivery statute; food delivery not covered. | https://www.mass.gov:443/news/ag-campbell-reaches-nation-leading-settlement-with-uber-and-lyft-secures-landmark-wages-benefits-and-protections-for-drivers |
| NYC minimum pay | Apr 1, 2025; grocery law Sep 10, 2025 | Pass all | 5/4/5/5/4 = 84 | $21.44 per hour before tips (official, DCWP): $19.96 phase-in plus 7.41% inflation adjustment. Two clocks, connected time and trip time, modelled at 60/40 utilisation. Per-minute figures ($0.357 connected, about $0.596 trip) are calculated from the official rate, not quoted by DCWP; counsel check the current rule text. Grocery expansion: 10% tip option and 7-day pay timing reported; effective dates vary by provision. | https://www.nyc.gov/site/dca/workers/Delivery-Worker-Public-Hearing-Minimum-Pay-Rate.page?utm_medium=email&utm_name&utm_source=govdelivery |
| DOL enforcement bulletin | May 1, 2025 | Fail gate 5: no pay numbers; design-relevant | Learn | Investigators directed not to apply the 2024 independent-contractor rule in enforcement; Fact Sheet 13 principles and the virtual-marketplace opinion letter govern. Split reading required: the rule remained relevant in private litigation. State tests unchanged. | http://dol.gov/newsroom/releases/whd/whd20250501 |
| Karnataka gig-worker law | Ordinance May 27, 2025; bill Aug 20, 2025 | Pass all | 5/4/5/5/3 = 82 | Welfare Board and fund; platform registration; cross-platform worker ID; welfare fee 1 to 5% of payout; contracts in simple language stating pay calculation and blocking conditions; algorithmic disclosure procedure; written deactivation reasons; grievance timelines (14-day internal, 45-day board). Interest 12% a year on overdue fees (reported from ordinance summaries). Fee rate by category and portal readiness still open in late-2025 reporting. Counsel check commencement. | https://www.medianama.com/2025/08/223-karnataka-gig-workers-welfare-bill-2025-explainer/ |
| Amsterdam dark-store zoning | Jun 2025 | Fail gate 5: no store or radius numbers in opened source | Learn | Raad van State upheld zoning confining rapid-delivery dark stores to business estates, out of residential areas (secondary source; primary judgment not opened). Site selection becomes a zoning-eligibility system; catchments must be re-tested from logistics zones. | https://veloq.com/resources/articles/dark-store-regulation-europe |
| Bihar gig-worker Act | Jul 23, 2025 | Pass, commencement unconfirmed | 4/3/4/4/3 = 66 | Welfare Board, platform registration within 60 days (reported), unique worker IDs, algorithmic-disclosure list on request, written deactivation reasons with human oversight, welfare fee 1 to 2% of payout (reported). Benefit figures (Rs 4 lakh accidental-death compensation and others) are reported scheme figures. Publication is not proof of commencement. Counsel check. | https://uniglobalunion.org/news/historic-law-passed-in-patna-india-for-gig-and-platform-workers-after-strikes-and-union-pressure/ |
| India festive capacity | Aug to Sep 2025 | Pass all | 4/3/5/4/3 = 70 | Capacity design with numbers: Flipkart 2.2 lakh seasonal opportunities across 28 states and 650 festive-only hubs (company statement reported); Amazon India 150,000+ seasonal opportunities in 400+ cities (company announcement). Navratri rider incentives about 20% of daily earnings in some regions (reported; companies did not respond in that report). Opportunities are not audited filled jobs. | https://press.aboutamazon.com/in/news/operations/2025/8/amazon-creates-over-150-000-seasonal-work-opportunities-nationwide-as-festive-season-approaches |
| Ireland PWD consultation | Oct 6, 2025 | Watch item: consultation, no duty in force | — | 2025 transposition step toward the Dec 2, 2026 EU deadline (official). Engineering preparation only: control-indicator logging, human-review queues, disclosure exports. Do not state an Irish presumption trigger. | https://enterprise.gov.ie/en/news-and-events/department-news/2025/october/20251006.html |
| India Labour Codes in force | Nov 21, 2025 | Pass all | 5/4/5/5/4 = 84 | Four codes in force. Gig worker, platform worker, and aggregator defined; aggregator contribution 1 to 2% of annual turnover capped at 5% of amounts paid to gig and platform workers (statutory formula). February 2025 Budget step: e-Shram registration, identity cards, PM-JAY health cover (Rs 5 lakh per family per year scheme amount; counsel check eligibility notification). Recognition is not employee status. Central rules and schemes still to be framed. | https://www.pib.gov.in/PressReleasePage.aspx?PRID=2206144&reg=1&lang=1 |
| UK Employment Rights Act | Dec 18, 2025 | Pass, duties phased | 4/3/2/4/5 = 62 | Royal Assent. Zero-hours reform architecture: guaranteed-hours offers from a reference period, shift notice, cancellation pay. Thresholds left to regulations; the 12-week reference period in secondary summaries is not final 2025 law. Split reading: the Act does not by itself reclassify Deliveroo-style riders; status still turns on substitution and control in case law. Counsel check commencement. | https://www.gov.uk/government/news/new-lawsbringthe-world-of-work-into-the-21stcentury |

## Near-misses and exclusions, with reasons

- Grab user foundation models (Sep 26, 2025): real ML system, but
  downstream tasks are ads, fraud, and churn; no dispatch or ETA
  result. Off-lane.
- Swiggy Hermes V3 analyst (Sep 3, 2025): strong agent engineering
  (SQL accuracy 54% to 93%), internal analytics tool, not delivery
  operations. Off-lane.
- Instacart agentic modeling and DoorDash causal ML joint
  optimization: on-lane, published 2026. Excluded by year; they
  belong to the 2026 sweep. No qualifying 2025 Instacart primary
  post on dispatch or ETA was located; Gojek produced no 2025
  primary post in this lane either. Coverage gaps, stated plainly.
- Walmart real-time Pay by Bank with Fiserv: announced 2024 for a
  2025 rollout; commercial launch announced Dec 8, 2026. A plan in
  2025, not a launched system. Excluded on date.
- Instacart Microblink card scanning: sound mechanism, no verifiable
  2025 publication date on the page opened. Excluded until dated.
- Getir 2025: the dark-store retreat closed in 2024; 2025 items are
  ownership disputes without operating numbers. No mechanism to teach.
- Zepto $450M raise (Oct 2025): funding only; folded into the Zepto
  economics candidate.
- FarEye PILOT, Shipsy Brain and AgentFleet, Bringg Performance AI,
  Shadowfax 360: all 2026 launches. Excluded by year.
- California Proposition 22: upheld Jul 25, 2024. Background only.
- Minnesota TNC pay formula ($1.28 per mile plus $0.31 per minute
  with passenger, $5 minimum): duties began Dec 2024; passenger
  service only. Available as a comparison inside the NYC or
  Massachusetts pieces, not a 2025 candidate.
- Locus ShipFlex: real product, no verifiable 2025 launch date in
  opened sources. Needs a dated primary source.
- LogiNext Mile app (Jun 17, 2025) and Shiprocket Copilot (Oct
  2025): thin mechanism detail, no outcome numbers. Minor
  candidates only if a month runs dry.

## Gaps to carry into drafting

- UPI and instant payments in Indian quick commerce: no 2025 primary
  launch with numbers found for Blinkit, Zepto, or Swiggy checkout
  changes or cash-on-delivery reduction. Needs a dedicated search of
  NPCI, payment-provider, and help-centre changelogs before any claim.
- Pay-by-bank at DoorDash and Uber Eats: no primary 2025 launch
  found. US food-delivery checkout stayed card-and-wallet based in
  2025 primary sources.
- Picking and packing automation inside dark stores: 2025 primary
  sources disclose network scale, inventory ownership, forecasting,
  and routing, with little on goods-to-person or automated storage
  throughput. Secondary pick-time claims are unverified and unused.
- Page-level extraction still needed before drafting: DoorDash
  Geo-Grid-Cache Table 1 cells, DeepFleet exact metric values,
  Bmart Project 2 tail figures, Eternal shareholder letter for
  Blinkit, ShipBob primary source for Inventory Placement Program
  transit and savings figures, Massachusetts exact January 2025
  pay-step date, Seattle ordinance fee and notice text, Karnataka
  and Bihar Gazette commencement status.
