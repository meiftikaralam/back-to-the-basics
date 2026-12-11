# Advisor brief — December 11, 2026

Private working material for Iftikar. This brief never publishes.

## The day in one paragraph

Two network decisions landed on the same day in Indian quick commerce, and they point the same way. BigBasket ended its bbDaily subscription service in all 18 cities today and folded that demand into BB Now quick commerce plus scheduled slots, with staff moved across (company statement via Inc42). Swiggy confirmed it is recalibrating Instamart in smaller markets, with analysts sizing 70 to 80 store closures (analyst estimates). The shared lesson for leadership: operators are retiring parallel networks and weak-density stores, and concentrating volume where orders per store per day cover fixed cost. In the United States, Amazon started small-scale field tests of van-to-doorstep robots in Austin, Texas, testing parallel work at the stop (Amazon newsroom). Uber's Tarot post gives the week's cleanest mechanism read: incentive allocation solved as a multiple knapsack problem, with budget utilization from about 68 percent to 99.99 percent in simulations (company figures).

## What to learn today

Incentive allocation as constrained optimization, from Uber's Tarot platform (primary engineering post).

The problem: hundreds of incentive programs compete for the same drivers and couriers, under separate quarterly team budgets. A prediction model can score each offer for each person. Prediction cannot decide which combination of offers fits the budgets. Uber's earlier answer was first-in, first-out ordering plus manual budget adjustments. Early offers blocked better ones, and budgets closed the quarter partly unspent.

The production approach has four parts. Segmentation supplies eligible people. Uplift models predict incremental impact and cost for each person and offer pair, across a vector of outcomes (trips, orders, utilization, earnings per hour), and a strategic weight vector converts that vector into one return score. Business owners can change the weights without retraining the models. A budget pacer runs a feedback loop over configured budget, observed spend, and predicted liability, and sets the spend cap for each run. A CP-SAT constraint solver then picks the highest-value set of assignments inside every budget and eligibility rule.

Two engineering decisions carry the results. First, solver choice follows problem shape. The problem is discrete, so a linear programming solver (HiGHS) needed more than 24 hours at 100,000 users, and CP-SAT solved the same data in minutes (company benchmark). Second, cost attribution shape decides feasibility. Spreading each incentive's cost across its duration created daily choke points where one predicted spike blocked sound assignments. Charging full predicted cost to the assignment day removed the choke points and took simulated utilization to 99.99 percent (company figure).

Failure modes to probe in any similar system: uplift models trained on past experiments drift when the optimizer changes who gets treated, so exploration budget needs an explicit owner; cross-vertical cannibalization hides inside single-metric objectives, which the weight vector exposes only if someone reviews the weights; pacer liability forecasts lag real payout timing, so overspend shows up late in the quarter.

Metrics that prove it works: budget utilization by team with zero overspend quarters, incremental trips per incentive dollar against a first-in baseline in controlled experiments, solver runtime at production scale inside service limits, and forecast error of the pacer liability model.

Papers and posts behind it: Uber Engineering, "Beyond Prediction: Solving the Multiple Knapsack Problem at Scale" (primary). DoorDash's reinforcement learning dispatch post (covered Dec 10) is the neighbouring read: learned objective weights inside a constrained optimizer.

## Questions to ask engineering leadership

1. Incentive allocation: which system decides which rider offers run when programs compete, and is the decision an optimizer with hard budget constraints or an ordering rule? Metric: budget utilization by program at quarter end, and incremental orders per incentive dollar. Weak answer: program teams set offers independently and finance reconciles after the fact.
2. Objective weights: who owns the trade-off weights between speed, cost, and rider earnings in dispatch and incentives, and how often do they change by zone and hour? Metric: a weight change log with experiment results attached. Weak answer: weights live in code constants with no named owner.
3. Store density discipline: what orders-per-store-per-day threshold triggers a store review, and which stores sit below it today? Metric: orders per store per day at the 10th percentile by city tier, against store fixed cost. Weak answer: network growth reported as store count without a per-store volume floor. BigBasket and Instamart both moved on this line this week.
4. Parallel networks: how many distinct delivery networks run in the same city today (subscription routes, scheduled slots, on-demand), and what does each cost per order? Metric: cost per order by network, split into picking, riding, incentives, and support. Weak answer: blended cost per order across networks. bbDaily's retirement is the reference case.
5. Stop-time economics: what share of route time is spent at the stop (park, find, walk, return), and which intervention attacks it with measured seconds? Metric: stop time distribution by route type, before and after any assist technology. Weak answer: robot or locker pilots reported without time saved per stop. Amazon has published no such number yet; ask for it in any vendor review.
6. Solver fitness: where the platform runs constrained optimization, does the solver match the problem shape (discrete choices, logical rules), and what is runtime at peak scale? Metric: solve time at 99th percentile against the decision deadline. Weak answer: a linear solver on a discrete problem, with feasibility rescued by heuristics.
7. Regulation readiness: which jurisdictions change pay or classification inputs in the next two quarters, and which app surfaces change with them? Metric: a dated list with jurisdiction, effective date, and owning team. Weak answer: legal tracking without engineering tickets. New York City sets a rate for all delivery apps in early 2027; monthly delivery reports are due December 25, 2026. Legal counsel must confirm positions before leadership acts.

## Trade-off table

Central trade-off of the day: one consolidated on-demand network against parallel specialized networks.

| Option | Gains | Costs | Condition that flips the choice |
| --- | --- | --- | --- |
| One on-demand network plus scheduled slots (BigBasket's move) | One picking and riding system to build, staff, and optimize; demand pools into denser dark store volume; slot option keeps early-morning habits | Higher cost per order on predictable standing demand; subscription households must change behaviour; peak picking load rises | Flips back if scheduled-slot and on-demand volume in a city stays too thin to cover dark store fixed cost, or if standing-order demand proves large and stable enough to fund its own routes |
| Parallel subscription network kept (bbDaily model) | Lowest cost per drop on dense, predictable society routes; no promise clock; loyal recurring demand | Second staff, vehicle, and planning operation; rigid routes run on low-need days; engineering maintains two order systems | Flips when subscription volume per route falls, or when the on-demand network reaches density where its marginal cost per added order beats the subscription route cost |
| Weak-density cities kept open (Instamart's prior map) | Market presence, rider supply, learning in new cities | Store fixed cost spread over few orders; losses concentrate in tier-II and tier-III networks | Flips when orders per store per day cross the level where contribution covers rent, staff, and rider cost; Instamart's exits mark cities below that line |

## Numbers to carry into the room

All rupee figures converted at Rs 92.4 to the dollar, December 11, 2026.

- BigBasket bbDaily shutdown: 18 cities, effective December 11, 2026; staff and delivery personnel moved to quick commerce; wallet balances remain usable (company statement via Inc42, reported).
- BigBasket fiscal 2026: net loss Rs 3,073 crore, about $333 million, widened 66 percent year on year; turnover Rs 8,223 crore, about $890 million, up 7.7 percent (Tata Sons annual report via Inc42, reported figures).
- Instamart network: 1,240 dark stores, 133 cities, September 2026 quarter (company figure). Exit of about 10 cities is 7.5 percent of the city count.
- Instamart exit sizing: 70 to 80 stores (5.6 to 6.5 percent of 1,240), up to Rs 100 crore (about $10.8 million) annualised loss reduction (Elara Capital analyst estimates). Quarterly adjusted EBITDA loss Rs 895 crore (about $96.9 million), company figure via reporting; annualised base Rs 3,580 crore.
- ICICI Securities estimate: Rs 150 to 200 crore (about $16 to $22 million) quarterly savings by the March 2027 quarter (analyst estimate).
- Amazon RIVR test: Austin, Texas; small-scale; Safety Ambassador supervision; customer opt-out; no robot count, autonomy level, or time-saved figure published (Amazon newsroom, primary). Rivr seed round $22 million in 2024 (reported).
- Uber Tarot: budget utilization about 68 percent to 99.99 percent in simulations after single-day cost attribution (company figures). Solver: more than 24 hours (linear programming) to minutes (CP-SAT) at 100,000 users, one incentive type (company benchmark).
- Chowdeck: $21 million Series B; 3.5 million registered users; 20 cities in Nigeria and Ghana; about 100,000 orders a day implied by 300,000 in three days (company claims via third-party LinkedIn summary, cross-checked across two summaries, not independently verified).

## Watch list

- Ghatkopar dark store closures, Mumbai: three stores (Blinkit, Zepto, BigBasket) reported shut December 11 after BMC, FDA, and MHADA action. Confirming evidence: official orders naming violations and duration, or company statements. Until then, allegation only. Legal counsel must confirm licensing exposure before leadership acts.
- Instamart city list and store count: Swiggy has not named the exiting cities. Confirming evidence: exchange disclosure, earnings call commentary, or store-count reporting for the December 2026 quarter.
- BigBasket break-even path: former chief executive indicated 12 to 15 months. Confirming evidence: BB Now order growth in the 18 bbDaily cities and scheduled-slot uptake in early mornings, expected in company updates through early 2027.
- Amazon robot test results: any published time saved per stop, intervention rate, or autonomy statement closes the open question in story 2. No date announced.
- New York City: monthly delivery reports due December 25, 2026; minimum pay rate for all delivery apps to be set in early 2027 (Department of Consumer and Worker Protection). Jurisdiction: New York City, New York, United States.
- Instacart ExtraCart and Clementine ads: second-store window economics and ad performance results, if Instacart publishes them, promote both from the Research queue.

## Reading queue

1. Uber Engineering, "Beyond Prediction: Solving the Multiple Knapsack Problem at Scale" — decides how incentive budgets should be allocated: optimizer shape, pacer design, and weight ownership. https://www.uber.com/iq/en/blog/solving-multiple-knapsack
2. Amazon newsroom, Austin delivery robot test — decides what evidence to demand from any stop-assist technology: time saved per stop and supervision cost. https://www.aboutamazon.com/news/transportation/amazon-delivery-robots-testing-innovation
3. Inc42, BigBasket bbDaily shutdown — decides the parallel-network question with current numbers: cost per order by network and the density threshold for keeping a second system. https://inc42.com/buzz/bigbasket-to-shut-bbdaily-in-18-cities-amid-quick-commerce-push/
