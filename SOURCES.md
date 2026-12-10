# Sources scanned

Primary engineering blogs come first. A story needs a primary source where one exists. Secondary reporting fills gaps and is labelled as reported, with the limit named at handover.

## Marketplace and delivery engineering blogs

- Uber Engineering, Uber Blog: https://www.uber.com/blog/engineering/ — maps, routing, arrival-time prediction, marketplace matching, delivery. Key starting post: DeepETA, https://www.uber.com/cr/en/blog/deepeta-how-uber-predicts-arrival-times
- DoorDash Engineering: https://careersatdoordash.com/blog/ — dispatch optimization, routing, supply and demand balance, Dasher pay systems. Key posts: Next-Generation Optimization for Dasher Dispatch, Scaling a routing algorithm using multithreading and ruin-and-recreate, Aligning Dispatch to Reality (reinforcement learning objective weights, Oct 2026), Supercharging DoorDash logistics through causal ML and joint optimization (May 2026).
- Swiggy Bytes: https://bytes.swiggy.com/all — assignment, routing, serviceability, arrival-time models, Instamart fulfillment. Key posts: Logistic Zones for Assignment, Assignment and Routing Optimization for Swiggy Instamart Delivery Part I and Part II, How ML Powers When is my order coming, Re-Architecting Swiggy's Logistics Systems, What Serviceability means at Swiggy.
- Zomato Tech and Blinkit: https://www.zomato.com/blog/ — food delivery systems, Blinkit dark stores, Hyperpure supply, billing and payouts at scale.
- Instacart Tech: https://tech.instacart.com/ — shopper batching and routing, catalog and inventory data, replacement recommendations, marketplace balance. Supporting read: IEEE Spectrum, The Algorithms That Make Instacart Roll.
- Amazon Science: https://www.amazon.science/ — middle-mile and last-mile routing, network design under uncertainty, fulfillment science.
- Walmart Global Tech: https://tech.walmart.com/ — store fulfillment, routing and scheduling agents, delivery estimates.
- Gojek Tech: https://www.gojek.io/blog — Southeast Asia marketplace, dispatch, and logistics systems.
- Grab Engineering: https://engineering.grab.com/ — dispatch, routing, and marketplace systems in Southeast Asia.
- Delivery Hero Tech: https://tech.deliveryhero.com/ — dispatch, logistics, and quick commerce systems across regions.
- Meituan Tech: delivery dispatch and routing research papers and posts, where reachable in English.

## Quick commerce operators

- Zepto: company newsroom, investor updates, and engineering talks. Zepto publishes little engineering detail directly, so claims about its systems need a named source and a limit note.
- Blinkit (Zomato): dark store network updates, delivery time reporting, partner store program.
- Swiggy Instamart: Bytes posts above, plus quarterly reporting on store count and city exits.
- BigBasket and BB Now: company updates on dark stores and delivery promises.
- Getir, Gorillas successors, and regional quick commerce operators: funding, consolidation, and city exit reporting for the economics lane.

## Delivery service providers and fulfillment platforms

- Locus: https://locus.sh/blogs/ — dispatch, route planning, delivery experience, tracking.
- FarEye: https://fareye.com/resources/blogs — multi-modal logistics execution, first-attempt delivery, carrier networks.
- Bringg: https://www.bringg.com/blog/ — delivery orchestration for retail fleets and carriers.
- Onfleet: https://onfleet.com/blog/ — small and mid-size fleet dispatch and route optimization.
- Shipsy: https://shipsy.io/blog/ — logistics orchestration in Asia Pacific and the Middle East.
- LogiNext: https://www.loginextsolutions.com/blog/ — last-mile routing and delivery management.
- DispatchTrack: https://www.dispatchtrack.com/blog/ — scheduled and big-and-bulky delivery execution.
- ShipBob: https://www.shipbob.com/blog/ — outsourced fulfillment, warehouse placement, delivery promises.
- Shiprocket and Delhivery (India): https://www.shiprocket.in/blog/ and Delhivery newsroom — shipping aggregation, sortation, and last-mile networks.
- Shadowfax (India): crowdsourced last-mile capacity for e-commerce and quick commerce clients.
- Onro, Clickpost, project44, FourKites: courier networks, post-purchase experience, and freight visibility where a story teaches a mechanism.

## Regulation, compliance, and hiring

- United States Department of Labor: worker classification rule under the Fair Labor Standards Act.
- New York City Department of Consumer and Worker Protection: minimum pay for app-based delivery workers.
- California Proposition 22 and state gig worker laws.
- European Union Platform Work Directive (Directive EU 2024/2831): employment presumption and algorithmic management rules, national transposition due December 2026.
- Spain Rider Law and United Kingdom gig worker case law (Uber v Aslam, Deliveroo).
- India: Code on Social Security 2020 for gig and platform workers, state gig worker laws (Rajasthan, Karnataka), food safety and dark store licensing.
- Hiring signals: company careers pages and job postings for dark store roles, delivery partners, logistics engineering, and operations leadership. Job postings show intent, and the edition labels them that way.
- Safety: rider safety reporting, helmet and insurance programs, dark store working conditions.

## LinkedIn, public posts

Scanned daily under the rules in `research/LINKEDIN_LANE.md`: public posts, Pulse articles, and company pages found through the public web index, summarized in original words with links, numbers cross-checked before use.

- Company pages: Blinkit, Zepto, Swiggy, Zomato, DoorDash, Uber, Instacart, Amazon Logistics, Walmart, Flipkart, BigBasket, Delivery Hero, Gojek, Grab, Delhivery, Shadowfax, Locus, FarEye, Bringg, Onfleet, Shipsy, ShipBob, dlivrd Technologies.
- Leadership and practitioner posts on dispatch, routing, dark stores, rider pay, classification, safety, and hiring.
- Job posts as hiring signals, labelled as intent.
- Conference and seminar announcements on last-mile analytics and operations research.

## Research and reference

- Operations research: vehicle routing problem literature, INFORMS publications, Amazon and DoorDash conference papers (KDD, ICML workshops).
- System design write-ups that label confirmed facts against common industry practice. Unconfirmed stack claims never run as company facts.
- Earnings calls and investor letters for dark store counts, delivery times, and order volumes. Figures from these sources are company figures and are labelled so.

## Source rules

- Check the company's own blog and releases before failing a candidate for a missing angle.
- Label company figures as company figures.
- A system design blog post is a teaching aid. It is not proof of a company's stack.
- Name the limit when only secondary sources are reachable.
- Record every candidate in the audit report, including the ones that fail the gates.
