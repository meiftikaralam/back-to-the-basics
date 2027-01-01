# Advisor brief, Jan 1, 2027 (private, never publishes)

## The day in one paragraph

India's New Year's Eve actuals landed: Eternal handled more than 11 million orders on Dec 31, 2026, its biggest day by count, at 90 percent on time with an 11-minute Blinkit average, while Zepto raised Rs 444.36 crore from existing investors at about 19 percent below its October 2025 share price with the listing still deferred. January 1 is a rules day everywhere else: India's e-commerce rules on sponsored labels, 30-day prior prices, and dark-pattern audits took effect with platform readiness unclear; Grab raised Singapore delivery fees as Central Provident Fund operator contributions step from 7 percent to 10.5 percent of net earnings; and delivery pay floors started in Seattle, California, Australia, and Taiwan. Spain's strike runs to Jan 2 with a retaliation allegation, and Indonesia's delivery rules missed their Dec 31 deadline with no issuance found.

## What to learn today

Peak capacity is a rate, not a total. Eternal's 11 million orders and Swiggy's 1,716 biryani orders a minute describe different things: the daily total sizes rider supply and store stock, while orders a minute at peak sizes dispatch throughput, kitchen acceptance, and rider queueing at pickup. A system provisioned for the daily average fails in the busiest thirty minutes, which is when on-time percentage is decided. Eternal reporting 90 percent on time at its largest-ever count, with the base stated, is the number to probe: what on-time definition, what promise window, and which zones or hours made up the late 10 percent.

## Questions to ask engineering leadership

- Peak: at your busiest thirty minutes, which saturates first, picker hands, rider supply, dispatch compute, or restaurant acceptance, and what metric showed it last peak?
- Promise: how is on-time defined in the 90 percent figure, promise window or fixed minutes, and who owns changing the promise when a zone saturates?
- Price history: can the pricing system serve the lowest price shown in the last 30 days, by product and store, at discount-announcement time, and how are bank offers and member coupons treated?
- Sponsored ranking: are paid placements labelled in every surface, search, home, and recommendations, and can ranking factors be explained publicly without exposing the full model?
- Pay clocks: how many rate tables with different clock definitions run today, and what is the release and rollback plan when a floor changes on a fixed legal date?
- Worker metrics: if a rider strikes or refuses offers, do activity metrics or future offer allocation change, and are those records retained for an inspectorate request?
- Assortment: when a dark store doubles its range, what happens to pick time at the 90th percentile, stockout rate, and working capital per store?

## Trade-off table

| Choice | Gains | Costs | Flips when |
|---|---|---|---|
| Wider dark store range | More order occasions per store | Longer picks, more stockouts, more shelf capital | Orders per store stop rising with range |
| Flat per-order fee for percentage obligations | Simple customer pricing | Fee income and obligation diverge by basket mix | Contribution rates step up again |
| Self-audit certificates | Fast compliance signal | Weak trust if audits fail publicly | Regulator moves to external audit |
| Bridge funding at lower price | Operations continue without listing | Lower reference price for public issue | Public valuation window reopens |

## Numbers to carry into the room

- Eternal Dec 31, 2026: more than 11 million orders, net order value above Rs 635 crore (about $71 million at Rs 90 to the dollar), 90 percent on time with all orders as base, Blinkit average 11 minutes, Zomato 30 minutes, more than 600,000 delivery partners. Company figures via chief financial officer post, no app split.
- Swiggy Dec 31, 2026: biryani peak 1,716 orders a minute against 1,336 a year earlier, up about 28 percent with last year's peak as base; 520,000 plates, 320,000 cakes. Company figures.
- Zepto placement: Rs 444.36 crore (about $49 million), Rs 30.63 a share against Rs 37.74 in October 2025, about 19 percent lower with that price as base; fresh issue Rs 8,010 crore to about Rs 7,566 crore; approved placement up to Rs 1,602 crore. Public notice as reported.
- Delivery Hero Dmarts: average assortment about 8,000 items in 2026 against about 4,000 in 2023, close to 900 Dmarts in October 2026. Company figures.
- India quick commerce advertising: Rs 1,325 crore in 2024 to Rs 4,000 crore in 2025, about $44 million. Pitch Madison report figures.
- Singapore: Grab delivery fee S$0.60 to S$0.70 (about $0.54 at S$1.29 to the dollar); operator Central Provident Fund share 7 percent to 10.5 percent of net earnings for covered workers aged 65 and below, combined 20 percent to 26 percent at age 35 and below. Law effective Jan 1, 2027, secondary reporting.
- Pay floors from Jan 1, 2027: Seattle $0.48 a minute plus $0.84 a mile or $5.54 an offer; California $20.88 an engaged hour at state rate plus $0.38 a mile; Australia A$31.80 to A$32.50 an engaged hour by vehicle; Taiwan higher of NT$47.1 an order or NT$256.25 an engaged hour. Laws and orders in force, legal counsel to confirm coverage.

## Watch list

- Jan 2, 2027, 9 a.m. Spain time: strike ends; turnout figures and any company response to the retaliation allegation confirm or close the item.
- Jan 4-5, 2027: DoorDash answers to lawmakers on the Instacart deal due; Justice Department second request already confirmed.
- Jan 8, 2027: New York City deactivation joint case plan due; Jan 13 hearing on implementing rules; Jan 17 start for services outside the injunction.
- Indonesia: ministerial regulation issuance after the missed Dec 31, 2026 deadline; three-month algorithm adjustment clock starts on the final text.
- India: first enforcement or guidance under the e-commerce rules, especially 30-day prior price methodology for location pricing and coupons.
- Zepto: further placement tranches toward Rs 1,602 crore and any refiled listing papers in the first half of 2027.

## Reading queue

- The Hindu BusinessLine New Year's Eve report, for peak numbers with bases: https://www.thehindubusinessline.com/economy/logistics/quick-commerce-food-delivery-platforms-clock-record-orders-as-india-rings-in-2027/article71879964.ece
- BestMediaInfo on January 1 e-commerce rules readiness, for the compliance build list: https://bestmediainfo.com/mediainfo/mediainfo-marketing/sponsored-listings-30-day-lowest-price-are-amazon-flipkart-and-quick-commerce-ready-for-january-1-12967126
- Report of Grab Singapore fees and the Central Provident Fund step-up, for pricing a percentage obligation: https://capitaltimes.asia/personal-finance/retirement/grab-zig-fees-rise-platform-workers-cpf-2027/
