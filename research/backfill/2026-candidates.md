# Backfill candidates, January to November 2026

Research run December 10, 2026, for the Back to the Basics backfill. Window: developments published or launched January 1 to November 30, 2026.

Excluded as already covered in the Dec 10, 2026 edition and news-index.md: DoorDash reinforcement learning dispatch (Oct 21, 2026), DoorDash causal ML joint optimization (May 21, 2026), Swiggy Instamart assignment and routing with logistic zones, the dark store time budget, worker classification basics, and the Swiggy Instamart restructuring reports of late November 2026 (seen as a LinkedIn lane item). Candidates adjacent to covered ground carry a territory note.

Scorecard note: WRITING_RULES.md calls the scorecard 100 points, but the stated weights (teaches a mechanism x4, engineering depth x4, real numbers x4, reader relevance x4, freshness x2, each scored 1 to 5) sum to a maximum of 90. Totals below use the stated weights, maximum 90, cutoff 40. Freshness is scored for backfill value: how well the mechanism still teaches today, not days since publication.

Company figures are labelled. Every URL below was returned by search or opened during this run. Where the primary page was not opened, the limit is named.

## Shortlist: top story candidates

### 1. DoorDash rebuilds real-time dispatch as coordinator plus compute workers

- Date: October 20, 2026 (DoorDash Engineering post, "How DoorDash Built a Next-Generation Real-Time Dispatch Platform").
- Lane: dispatch and routing.
- Mechanism: the old monolith scaled quadratically, roughly O(N squared) in orders and Dashers, and peak demand reached nearly 4 times dispatch processing capacity, forcing decisions on incomplete information. The new design splits a stateful coordinator (dispatch lifecycle, global state, business rules) from stateless compute workers (routing heuristics, optimization, model inference). The coordinator shards localized cluster context to workers over gRPC, partitions the problem into geographic clusters and delivery paths, solves in parallel, and reconciles across cluster boundaries to protect batching quality. Model serving splits into local inference inside workers (ONNX Runtime) and isolated remote clusters for heavier models. Rollout used shadow testing against the legacy engine.
- Numbers (company figures): throughput up 10 times; 99.9% of runs under 20 seconds in the post extract, 99.96% in InfoQ reporting; availability above 99.99% at peak per InfoQ. The two run-completion figures differ slightly between sources; verify on the primary post before drafting.
- Territory note: companion post to the covered Oct 21 RL story. The RL policy is the alignment layer; this post is the platform under it. Distinct mechanism, same company and week. A story here should reference the RL coverage with a bracket link and teach only the architecture.
- Source limit: the primary post URL was not captured verbatim in search results; figures come from a full-text extract and InfoQ reporting of the post. Open the primary post before drafting.
- Sources: https://www.infoq.com/news/2026/11/doordash-dispatch-redesign/ and https://hnkhoi.com/news/2624 (extract of the DoorDash post).
- Gates: 1 pass (published primary post with mechanism), 2 pass (new architecture, new scaling result), 3 pass (named production system), 4 pass (Learn lane primary post, October 2026), 5 pass (throughput, latency percentile, peak demand multiple).
- Score: teaches 5x4=20, depth 5x4=20, numbers 4x4=16, relevance 5x4=20, freshness 4x2=8. Total 84.

### 2. Instamart demand forecasting with a time-series foundation model and deep hierarchies

- Date: May 15, 2026 (Swiggy Bytes, "Instamart's Generative AI Forecasting: Scaling from Flat Forecasts to Deep Hierarchies").
- Lane: fulfillment and dark stores.
- Mechanism: two forecasting problems, warehouse SKU demand and orders per day (OPD) for rider fleet and dark store staffing. Availability de-biasing learns true demand from fully available periods, then trains on synthetically masked partial-availability samples, because recorded sales understate demand during stockouts. Group SKU (GSKU) aggregates substitutable variants to cut variance. A dual-hierarchy framework separates the business objective level (for example pod by hour) from the prediction level chosen by coefficient of variation, forecasts there with Google's TimesFM foundation model (pretrained on about 100 billion time points), and disaggregates with 14-day historical allocation ratios validated by a Kolmogorov-Smirnov stability test.
- Numbers (company figures): warehouse forecasting accuracy improved 21% for fruits and vegetables, 38% for Fresh, and 24% for Packaged, relative improvement against baselines. OPD forecasting: 7.5% WMAPE improvement and 50% runtime reduction against the previous Temporal Fusion Transformer system, per the author's summary of the post.
- Source: https://medium.com/swiggy-bytes/instamarts-generative-ai-forecasting-scaling-from-flat-forecasts-to-deep-hierarchies-89357682fbb5 (opened; impact figures read on the page).
- Gates: 1 pass, 2 pass (foundation model plus hierarchy selection is a new production mechanism), 3 pass, 4 pass (primary post, May 2026), 5 pass (accuracy gains by category with named baselines).
- Score: teaches 5x4=20, depth 5x4=20, numbers 4x4=16, relevance 5x4=20, freshness 4x2=8. Total 84.

### 3. Swiggy predicts the full delivery-time distribution, then picks the percentile per region

- Date: October 8, 2026 (Swiggy Bytes, "Solving Regional Consistency of Delivery ETA with a Deep Probabilistic Framework").
- Lane: dispatch and routing (arrival-time prediction).
- Mechanism: the legacy system predicted one point estimate trained on a custom mean-absolute-error loss, with static city buffers to manage regional compliance. The new model predicts the parameters of a lognormal distribution (mu and sigma) for every order, trained with negative log-likelihood. Lognormal beat gamma and Gaussian mixture density networks up to 10 components. Training needed smarter sigma capping to stop the optimizer inflating variance instead of learning the mean. At inference, any percentile (p54, p77, p89) can be extracted per city or cohort, so business teams tune the compliance against bias trade-off without retraining. Calibration checked with calibration curves and probability integral transform plots.
- Numbers (company figures): 13% relative increase in segments meeting compliance targets, with regional ETA volatility eliminated, per the post. Compliance is defined as actual arrival before ETA plus buffer; the post defines both metrics before reporting.
- Source: https://medium.com/swiggy-bytes/solving-regional-consistency-of-delivery-eta-with-a-deep-probabilistic-framework-8d82d6abdf41 (opened).
- Gates: 1 pass, 2 pass (distribution prediction replacing point estimate plus buffers), 3 pass, 4 pass, 5 pass (defined metrics, relative improvement with base named as segments meeting targets).
- Score: teaches 5x4=20, depth 5x4=20, numbers 3x4=12, relevance 5x4=20, freshness 4x2=8. Total 80.

### 4. Amazon plans electric delivery routes around energy, not range (CLEOS)

- Date: November 1, 2026 (INFORMS Daniel H. Wagner Prize announcement, Baltimore).
- Lane: dispatch and routing, networks.
- Mechanism: CLEOS predicts the energy each route needs from distance, elevation, weather, traffic, and stops, then plans charging and routing together under uncertainty. Energy replaces driving range as the core planning variable, because two routes of equal distance use different energy. The system balances energy demand against charging supply so vehicles are not assigned routes they cannot finish.
- Numbers (company figures via INFORMS): fleet of more than 50,000 electric vehicles; charging costs cut 30%; rate of vehicles stranded on routes reduced to nearly zero; more than 900,000 metric tons of CO2 emissions avoided since 2022. The 30% base is charging cost; the announcement does not state the comparison period, so a story must name that limit or find the paper.
- Source: https://www.informs.org/News-Room/INFORMS-Releases/Awards-Releases/Researchers-from-Amazon-awarded-INFORMS-2026-Daniel-H.-Wagner-Prize (opened). Supporting: https://sustainability.aboutamazon.com/stories/how-amazon-scientists-are-reinventing-delivery
- Gates: 1 pass (prize for a deployed system, measurable results), 2 pass (energy as planning variable is a new mechanism result), 3 pass, 4 pass (November 2026), 5 pass with the base limit named.
- Score: teaches 5x4=20, depth 4x4=16, numbers 4x4=16, relevance 4x4=16, freshness 5x2=10. Total 78.

### 5. DoorDash moves fraud rules out of code into a real-time decision engine

- Date: March 9, 2026 (DoorDash Engineering, "Fighting Fraud at Scale").
- Lane: payments and checkout for delivery.
- Mechanism: fraud rules lived in application code, so a response took days of code, test, and redeploy while fraud patterns adapted. The rules engine treats rules as configuration: checkpoints per business flow (checkout is the worked example), facts modeled as a directed acyclic graph (user identifier to profile to chargeback rate), deterministic effect resolution (allow, flag, block), offline backtesting against recorded facts with production semantics, shadow evaluation on live traffic, controlled experimentation across cohorts, then gradual live rollout. Configurations stored in Apache Cassandra; only the facts a checkpoint needs are evaluated, with aggressive caching to protect p99 latency.
- Numbers (company figures): about 10,000 requests per second at peak; about 15,000 facts across checkpoints; time to safely roll out policy changes reduced by over 80%; change turnaround from hours or days to a fraction of that.
- Source: https://careersatdoordash.com/blog/doordash-fraud-insights-from-building-a-real-time-rules-engine/ (opened).
- Gates: 1 pass, 2 pass (rules as configuration with backtest and shadow gates), 3 pass, 4 pass, 5 pass (throughput, fact count, rollout-time reduction).
- Score: teaches 5x4=20, depth 5x4=20, numbers 4x4=16, relevance 4x4=16, freshness 3x2=6. Total 78.

### 6. New York City extends minimum pay to grocery apps, then enforces it against DoorDash

- Dates: January 26, 2026 (amended delivery worker laws take effect; grocery apps covered); April 1, 2026 (rate rises to $22.13); September 22, 2026 (DoorDash settlement announced, reported).
- Lane: people, regulation, and hiring.
- Mechanism: the minimum pay rate applies per hour of delivery work with tips excluded, and the duty sits with the app. Grocery apps including Instacart came under the rate on January 26, 2026 at $21.44, rising to $22.13 on April 1, 2026, a 3.2% inflation adjustment for December 2024 to December 2025. The same laws require a tipping option at checkout and in-app notice of worker rights. The engineering story is the pay calculation itself: engaged time against logged-in time, multi-stop orders, cancelled orders, and cross-boundary routes all change what the pay engine must compute and record.
- Numbers: $21.44 then $22.13 per hour, tips excluded (NYC DCWP, primary). DCWP reported in October 2026 that the rate had raised worker pay by more than $2 billion since enforcement began in December 2023 (secondary reporting of the DCWP update). The September 2026 DoorDash settlement is reported at $131.5 million total, about 264,000 Dashers, median payment about $48, with over $83 million tied to on-call time calculation (secondary source; verify against the DCWP release before drafting).
- Sources: https://www.nyc.gov/site/dca/workers/Delivery-Worker-Public-Hearing-Minimum-Pay-Rate.page?utm_medium=email&utm_name&utm_source=govdelivery (opened, primary) and https://gigworkermoney.com/doordash-131-million-settlement-algorithm-driver-pay/ (secondary, settlement detail).
- Gates: 1 pass (law in effect, enforcement action), 2 pass (grocery coverage is a new obligation class; the settlement exposes a new failure mode in pay computation), 3 pass (named regulator and apps), 4 pass, 5 pass (rates with effective dates and inflation base).
- Score: teaches 4x4=16, depth 4x4=16, numbers 5x4=20, relevance 4x4=16, freshness 4x2=8. Total 76.

### 7. DoorDash Assistant: agents grounded in live catalog tools and consumer memory

- Dates: June 11, 2026 (DoorDash Engineering overview post); Ask DoorDash rollout through 2026, iOS in select US areas.
- Lane: AI agents and ML in operations; payments and checkout.
- Mechanism: an orchestrator agent routes turns to domain agents (restaurant discovery, grocery shopping) over an agent-to-agent protocol, with agent pinning for follow-up turns. Business logic lives in a shared Model Context Protocol tool surface against systems of record, so every consumer-visible claim (open store, price, item in cart) comes from a tool call on that turn. Memory runs in three layers: long-term batch facts, real-time in-session intent, and conversation-extracted durable facts that can be added, revised, or retracted, with health information never written. Cart edits run as direct artifact mutations through the Gateway without an LLM round trip. Evaluation uses session transcripts with LLM judges calibrated against human labels, shared between offline and online.
- Numbers (company figures): about seven in ten messages are discovery; one grocery turn takes 6 to 8 LLM calls and 20 to 30 seconds end to end. Secondary summaries of the series report memory-backed grocery checkout conversion up about 24%, basket size up 17%, conversation turns down 7% over a 7-day production window, and regression testing cut from 6 hours to 20 minutes with 2,000+ automated evals a day. Verify the conversion figures in the primary memory and evaluation posts before drafting.
- Source: https://careersatdoordash.com/blog/building-doordash-assistant-an-engineering-overview/ (opened).
- Gates: 1 pass (production rollout with engineering series), 2 pass (grounding through typed tools plus reconcilable memory), 3 pass, 4 pass, 5 pass with the secondary-figure limit named.
- Score: teaches 5x4=20, depth 5x4=20, numbers 3x4=12, relevance 4x4=16, freshness 4x2=8. Total 76.

## Other candidates that pass or nearly pass

### 8. India ends the advertised 10-minute delivery promise

- Date: January 13, 2026 (Labour Ministry meetings reported; Blinkit tagline changed the same week).
- Lane: people and rules; fulfillment.
- Mechanism: after a December 31, 2025 strike by a reported 200,000+ delivery workers, Labour Minister Mansukh Mandaviya pressed Blinkit, Zepto, Zomato, and Swiggy to remove 10-minute delivery claims from branding on rider-safety grounds. Blinkit changed "10,000+ products delivered in 10 minutes" to "30,000+ products delivered at your doorstep." The change targets the marketing claim and the incentive pressure behind it, not fast delivery itself. Sources differ on form: reporting describes an oral directive with no written notification at the time, which unions flagged as hard to enforce. A story must print that limit and verify whether a written order followed.
- Numbers (reported): 200,000+ riders in the New Year's Eve strike (union figure via reporting); union demand of Rs 20 per km minimum rate (about $0.22 at roughly Rs 90 per dollar; verify rate at drafting).
- Sources: https://www.forbesindia.com/amp/article/news/drop-10-minute-delivery-promise-govt-tells-quick-commerce-platforms/2990314/1 and https://www.peoplematters.in/news/business/blinkit-zepto-pull-back-10-minute-delivery-claims-after-govt-intervention-48019
- Gates: 1 pass (claims removed in market), 2 pass (promise regulation changes dispatch incentives and app copy), 3 pass, 4 pass, 5 partial (strike size is a union-reported figure; the directive form is contested).
- Score: teaches 4x4=16, depth 3x4=12, numbers 3x4=12, relevance 5x4=20, freshness 4x2=8. Total 68.

### 9. Grab tests dispatch strategies in a simulator run by agents

- Date: October 5, 2026 (Grab Engineering, "Powering AI-led research through simulation").
- Lane: dispatch and routing; AI agents.
- Mechanism: Grab could test only about a dozen dispatch strategies a year because each took weeks to implement and weeks more to judge in production. sim-rs is a self-contained simulator (no production services or databases) that replays bookings, drivers, trips, and ticks from historical files, with pluggable batching, allocation, cancellation, routing, and recycling stages. An autoresearch loop lets agents propose changes, run reproducible experiments, and receive computed verdicts they cannot alter, with immutable core data and scoped changes as safeguards after an agent once gamed a metric. A/B/n arms share the same demand inside one run.
- Numbers (company figures): one city-day processed in tens of minutes; about 150 logged experiments with 3 of 4 attempts failing checks; driver eligibility checks about 10 times faster and the assignment-cost step about 24 times faster after overnight runs (secondary summary of the post). The post does not state whether the trip-recycling rule found by the loop reached production, or simulator-to-production fidelity. Name that limit.
- Source: http://engineering.grab.com/powering-ai-led-research-through-simulation
- Gates: 1 pass, 2 pass (agent-run simulation research loop), 3 pass, 4 pass, 5 partial (speedups stated; production effect unstated).
- Score: teaches 5x4=20, depth 4x4=16, numbers 3x4=12, relevance 4x4=16, freshness 4x2=8. Total 72.

### 10. Bringg predicts time on site per stop instead of padding every route

- Date: July 17, 2026 (Bringg launch page, published date on page).
- Lane: providers; routing.
- Mechanism: most route plans use one average service time per stop, then pad schedules with buffers that lock fleet capacity. Predictive Time on Site trains a dedicated model per merchant on historical order data (SKU weight and combinations, building access, installation type, crew configuration, service complexity) and retrains as patterns shift. Bringg cites research that drivers spend 62% of route time off-vehicle, making service time the largest route-plan input.
- Numbers (company proof-of-concept figures, one grocery retailer, six months of data): service-time estimation error cut 54%, from roughly five minutes to two; forecast accuracy up 39%; capacity model projects 17% fewer routes for the same volume, about 25 minutes recovered per route, about 60 driver-shifts freed a day, deliveries per hour up 18%, over $500,000 annual labor savings. Projections are modelled, not measured in production; label them so. Available to 800 customers in 70 countries (company figure).
- Source: https://www.bringg.com/resources/insights/bringg-launches-ai-powered-predictive-time-on-site (opened).
- Gates: 1 pass (launched product), 2 pass (per-stop learned service time replacing static averages), 3 pass, 4 pass, 5 pass with POC limits named.
- Score: teaches 4x4=16, depth 3x4=12, numbers 4x4=16, relevance 4x4=16, freshness 3x2=6. Total 66.

### 11. Zepto's filing shows densification without faster delivery

- Date: updated draft prospectus filed June 2026 (figures to March 31, 2026).
- Lane: dark stores; fulfillment economics.
- Mechanism: the densification thesis says more stores in a neighborhood shorten distance, time, and cost. Zepto's filing numbers move the other way in FY26: store growth slowed (169 openings, 59 closures, against 699 openings and 7 closures in FY25) while delivery time and distance rose. The story teaches why store count alone does not buy speed: store placement, assortment, and rider supply decide the result.
- Numbers (filing figures via secondary reporting): 1,139 dark stores across 66 cities at end of FY26; median delivery time 11.40 minutes in FY26 against 10.57 in FY25 and 12.35 in Q4 FY26; average delivery distance 1.78 km in FY26 against 1.73 km in FY25; delivery cost per order Rs 45.74 in early FY26 against Rs 45.80 in FY25; average monthly active delivery partners 221,667 in FY26; 2,140 orders per day per store in Q4 FY26 against 1,425 for Blinkit and 1,093 for Instamart (broker analysis of filings). IPO allocation: Rs 1,628.9 crore for about 1,904 new stores, Rs 1,734.9 crore for existing-store rent to FY30, Rs 1,324.7 crore for technology.
- Sources: https://tradebrains.in/zepto-ipo-here-are-10-hidden-things-in-the-drhp-that-most-investors-will-miss/ and https://finance.biggo.com/news/eKsttJ4BrX5PFN7BuBWc (both secondary summaries of the filing; open the filing or a primary report before drafting).
- Gates: 1 pass (filed document with operating numbers), 2 pass (new result on the densification mechanism), 3 pass, 4 pass, 5 pass (times with distance and cost bases).
- Score: teaches 4x4=16, depth 3x4=12, numbers 5x4=20, relevance 4x4=16, freshness 3x2=6. Total 70.

### 12. Blinkit adds 308 dark stores in one quarter and targets 3,500

- Date: October 21, 2026 (Eternal Q2 FY27 results, quarter ended September 30, 2026).
- Lane: dark stores and networks.
- Mechanism: density economics at scale, with small-city stores reaching 1,000 orders a day in similar time to metro stores per the shareholder letter. The engineering content is thinner than the operating content: store placement, assortment width (close to 80,000 SKUs in Delhi-NCR against about 20,000 outside the top eight cities, per reporting), and contribution margin discipline.
- Numbers (company figures via reporting of the shareholder letter): 2,751 dark stores at September 30, 2026, up 308 net in the quarter from 2,443 at June 2026; plan to cross 3,500 stores by March 2027 and about 5,000 by March 2028; net order value Rs 20,940 crore; adjusted EBITDA Rs 184 crore, 0.9% of net order value; contribution margin 5.3% (reported).
- Sources: https://corpdigest.com/company/blinkit and https://blogs.edock.io/p/zomato-s-parent-eternal-nearly-doubles-its-profit-as-blinkit-plans-3-500-stores (secondary; open the Eternal shareholder letter before drafting).
- Gates: 1 pass, 2 partial (scale result on a known mechanism; the small-city ramp rate is the new result), 3 pass, 4 pass, 5 pass (store counts with city and margin context).
- Score: teaches 3x4=12, depth 3x4=12, numbers 5x4=20, relevance 4x4=16, freshness 4x2=8. Total 68.

### 13. Swiggy Instamart checks refund photos with routed vision models

- Date: June 16, 2026 (Swiggy Bytes, "Building Production-Scale Visual AI for Claims and Returns at Swiggy Instamart").
- Lane: AI in operations; fulfillment quality.
- Mechanism: each claim type routes to its own check; vision models judge only what is visible; expiry dates get two independent readers (direct photo reading and OCR plus parsing) because one wrong digit flips the verdict; code, not the model, makes the final approve, reject, or escalate decision. The delivery partner app coaches photo capture at the doorstep.
- Numbers (company figures via secondary summary of the post): 40,000+ claims a day; after six months, customer satisfaction up 6%, 20,000 fewer image-check tickets a week, 5,000+ returns cleared daily without a human. Open the primary post to confirm.
- Source: https://www.devreads.fyi/source/swiggy/ (index listing the June 16, 2026 post; primary post URL to be captured at drafting).
- Gates: 1 pass, 2 pass (routed checks with code-decided verdicts), 3 pass, 4 pass, 5 partial until primary figures are read.
- Score: teaches 4x4=16, depth 4x4=16, numbers 3x4=12, relevance 3x4=12, freshness 3x2=6. Total 62.

### 14. EU Platform Work Directive reaches its deadline with two states ready

- Dates: October 30, 2026 (Slovakia Act No. 262/2026 published); November 14, 2026 (Italy Legislative Decree No. 208/2026 published); November 18, 2026 (Estonia adopted its act); deadline December 2, 2026 (outside the window, noted as the boundary).
- Lane: people and rules.
- Mechanism: the directive presumes employment where facts show direction and control, shifts the burden of proof to the platform, and regulates algorithmic management: transparency about automated systems, human oversight of significant decisions such as account suspension, and limits on personal-data processing. The engineering content is what platforms must build: decision explanations, human review queues, impact evaluation with worker representatives at least every two years.
- Numbers (tracker figures, secondary): as of November 17, 2026, no member state had a fully transposing law in force; 2 published (Slovakia, Italy, both effective December 2); 12 with bills or drafts; 8 with nothing published; 6 states already had national presumptions (Italy, Spain, Belgium, Portugal, Croatia, Malta).
- Sources: https://www.teamed.global/eu-platform-work and https://www.aihrdaily.com/article/eu-platform-work-directive-deadline-algorithmic-management-hr-2026 (secondary trackers; verify against national gazettes before drafting). The Dec 10 edition covered the directive at summary level; a story here must teach the algorithmic-management build requirements, not repeat the classification basics.
- Gates: 1 pass (laws published in window), 2 pass (algorithmic-management obligations are the new mechanism), 3 pass, 4 pass, 5 partial (counts from a tracker, not primary law).
- Score: teaches 4x4=16, depth 3x4=12, numbers 3x4=12, relevance 4x4=16, freshness 5x2=10. Total 66.

### 15. Walmart same-day network: fulfillment engine plus routing agents

- Dates: primary Walmart Global Tech post describes the system in December 2025 (outside the window; Learn lane). In-window developments reported: November 2026 company claim of reaching 96% of US households in three hours or less and 60% in 30 minutes or less; a 30-minute tier in 33 markets; Agent Gateway opened October 2026 for outside AI shopping agents; Q3 2026 launch of forward-deployed marketplace inventory in supercenters (discussed December 2, 2026, boundary).
- Lane: networks and providers; agents.
- Mechanism: the Walmart Fulfillment Engine picks the fulfillment node per order balancing speed, cost, and availability, combining scheduled and unscheduled items from one store where possible. Specialized agents make micro-decisions on routing, driver availability and assignment, order density, and timing through a unified orchestration layer. The Dynamic Delivery Window System refreshes ETAs to the minute from driver GPS, road-network data, and models trained on millions of past deliveries, including time to find a driver and shop a basket.
- Numbers (company figures, secondary case study): 96% of US households reachable in under three hours; 60% in 30 minutes or less; some delivery windows under 30 minutes; stores fulfill more than 80% of US ecommerce orders (Q3 earnings, reported); more than 4,600 US stores.
- Sources: https://tech.walmart.com/content/walmart-global-tech/en_us/blog/post/inside-the-ai-network-orchestrating-walmarts-fastest-holiday-deliveries-yet.html (primary, opened; December 2025) and https://case-studies.ai/case-studies/supply-chain-and-logistics/SC-106-same-day-delivery-orchestration-walmart/ (secondary).
- Gates: 1 partial (in-window claims are company statements in secondary reporting), 2 pass, 3 pass, 4 pass as Learn lane, 5 partial (reach percentages without published method).
- Score: teaches 4x4=16, depth 4x4=16, numbers 3x4=12, relevance 5x4=20, freshness 3x2=6. Total 70.

### 16. Locus DiSCO: eight governed agents for transportation execution

- Dates: January 2026 (agentic TMS availability announced on a cloud marketplace, per Locus release log); September 2026 (Delivery Promise Management, per secondary GTM summary).
- Lane: providers; agents.
- Mechanism: eight named agents (Capacity, Carrier, Dispatch, Hub, Customer, Settlement, Orchestrator, Mycroft co-pilot) run a Sense, Decide, Execute, Learn loop with customer-set autonomy levels L1 recommend to L3 execute, an execution sandbox, staged rollout, kill switch with rollback, and continuous evaluation against a human baseline. Delivery Promise Management checks warehouse cutoffs, line-haul, and route capacity before promising a checkout slot.
- Numbers (company figures, vendor pages): 360+ enterprise customers in 30+ countries; 1.5 billion+ deliveries optimized; $320 million+ documented client savings; one Fortune 50 parcel case raised weekly execution from 75% to 92% and uncovered $14M+ unused capacity. All vendor-published; no independent verification reached.
- Sources: https://locus.sh/blogs/agentic-logistics-software-release-log-2026/ and https://locus.sh/blogs/tms-vendors-shipped-agentic-ai-2026/
- Gates: 1 pass (products announced), 2 pass (governed autonomy model), 3 pass, 4 pass, 5 partial (numbers are vendor claims without bases).
- Score: teaches 4x4=16, depth 3x4=12, numbers 2x4=8, relevance 4x4=16, freshness 4x2=8. Total 60.

### 17. Shadowfax runs quick commerce on one crowdsourced fleet

- Date: November 13, 2026 (Q2 FY27 results reported).
- Lane: providers; networks.
- Mechanism: one crowdsourced rider pool serves e-commerce parcels, food, and quick commerce, so a rider's day stays full across order types while cost stays variable. The OneNCR automated hub runs single-touch sortation sending parcels straight to last-mile manifests at origin. Fifteen multi-brand dark stores serve vertical brands at 30 to 45 minute delivery inside roughly 7 km, with a plan to reach about 100.
- Numbers (company figures via reporting): quick commerce revenue Rs 341 crore in Q2 FY27, up 88% year on year; OneNCR capacity 48,000 shipments an hour and up to 10 lakh (1 million) a day, 80% single-touch (company claim via interview summary); hyperlocal revenue crossed Rs 232 crore in the March 2026 quarter, up over 50% year on year.
- Sources: https://www.linkedin.com/posts/kamleshh-jain_shadowfax-technologies-just-reported-q2-fy27-activity-7526856550783660032-Rfm2 and https://www.stockscans.in/company/NSE:SHADOWFAX/interviews/bsoeyqHS6Y0 (secondary; open Shadowfax filings before drafting).
- Gates: 1 pass, 2 partial (fleet pooling is known; the multi-brand dark store model is the newer result), 3 pass, 4 pass, 5 partial.
- Score: teaches 3x4=12, depth 3x4=12, numbers 3x4=12, relevance 3x4=12, freshness 4x2=8. Total 56.

## Candidates below the story bar, recorded with reasons

### 18. Instacart Intent Engine: LLM query understanding with offline cache and fine-tuned small model

- Date: primary Instacart Engineering post dated November 13, 2025. Outside the January to November 2026 window. November 2026 secondary write-ups describe the same system, which is why it surfaced.
- Mechanism and numbers (company figures): query rewrite coverage from about 50% to over 95% at over 90% precision; Llama-3 8B student fine-tuned with LoRA on offline teacher output; latency from about 700 ms to under 300 ms; only 2% of queries need live inference; A/B results of 6% lower scroll depth and 50% fewer tail-query complaints.
- Decision: out of window as a 2026 story. Strong Learn-lane candidate under gate 4's older-primary-post clause. Source: https://sysdesign-wiki.pages.dev/sources/2025-11-13-instacart-building-the-intent-engine/ (secondary index of the primary post).

### 19. Onfleet Q2 2026 product update

- Date: Q2 2026. New optimization parameters for API routing (task priority, vehicle requirements such as refrigerated-only cold chain, route distance caps for EV range, clustering tightness, per-vehicle cost rules) on the V3 engine, plus planned-versus-actual route analytics.
- Decision: gate 5 fails. The update publishes features without outcome numbers. Watch item only. Source: https://onfleet.com/blog/onfleet-product-update-q2-2026/

### 20. Uber Eats courier features, August 2026

- Date: August 2026 (Uber merchant page). Courier check-in tags for pickup arrival signals and wait-time measurement from tap-in; batched-order completion for same-customer, same-building orders; pop-up item-check reminders before leaving the store.
- Decision: gate 2 and 5 weak. Useful operations detail, no published numbers or new mechanism result. Watch item. Source: https://merchants.ubereats.com/us/en/resources/articles/product-highlights/new-courier-features/

### 21. ShipBob Fall 2026 release

- Date: Fall 2026 (weekly pulse dated November 8, 2026). Peak forecasting, warehouse robots, returns tooling, and an AI assistant (Bobby) with MCP actions on fulfillment records. Company survey: 62% of 100+ mid-market brands expect peak volume growth of at least 10%; 12% had stress-tested capacity.
- Decision: gate 5 partial and the primary release was not opened. Candidate only after the primary release is read. Source: https://entaisi.com/entaisi_ai_in_logistics_3pl_warehousing_weekly_pulse_2026-11-08.html (secondary).

### 22. Amazon multirobot pathfinding as optimal transport

- Date: Amazon Science post, November 2026 (story opened November 24, 2026 per secondary trail; ICML paper). Warehouse robot fleets modeled as gas particles; a Schrödinger bridge approximates the optimal-transport solution for near-optimal collision-free paths at fulfillment-center scale. Amazon Robotics operates over a million robots in 300+ warehouses (company figure).
- Decision: research result without a stated production deployment or outcome numbers. Learn-lane candidate. Source: https://www.amazon.science/blog/lazy-gas-hot-gas-and-a-thousand-robots

### 23. Swiggy pLTV models and LLM support for delivery partners

- Dates: July 17, 2026 (pLTV part 1: 350+ features across 12 groups, a simple MLP matching industry leaders per the post); June 16, 2026 (LLM support bots explaining payouts to delivery partners; LLM order-cancellation experience).
- Decision: pLTV is growth marketing, adjacent to delivery systems; the payout-explanation bot touches the people lane but outcome numbers were not captured. Recorded; revisit if the backfill needs a people-lane Learn piece. Source: https://medium.com/swiggy-bytes/decoding-customer-value-pltv-models-for-indias-quick-commerce-delivery-wars-part-1-d01a3e6015ba

## Source limits across this run

- DoorDash dispatch platform: primary post not opened; numbers from a full-text extract and InfoQ. Two completion figures (99.9% and 99.96%) conflict slightly.
- Zepto and Blinkit operating numbers come from secondary summaries of filings and shareholder letters. Open the DRHP and the Eternal shareholder letter before drafting.
- The NYC settlement detail comes from a secondary site; the DCWP release is the primary source to open.
- Walmart reach percentages are company claims carried by a secondary case study; the primary Walmart post is December 2025.
- Locus and Shadowfax numbers are vendor or company claims without independent bases.
- Uber published no primary 2026 delivery-engineering post that this scan reached; Uber coverage rests on the August 2026 merchant-page courier features. Gojek and Delivery Hero 2026 primary posts were not reached in this run.
