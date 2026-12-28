# Advisor brief, Dec 28, 2026 (private, never publishes)

## The day in one paragraph

The DoorDash December 27 checkout outage is the day's reliability signal: home screen up, order path down, 47 minutes from acknowledgement to resolution, cause still undisclosed, five weeks after a similar order incident blamed on a database connection issue. Beside it, Seattle enters the last four days of 2026 with its January 1, 2027 per-mile pay rate still unpublished, which blocks clean rate-table versioning for every platform paying Seattle delivery workers. The quieter items point the same way: assortment keeps widening in India dark stores (books, 50,000 Instamart variants) and ShopeeFood is buying density in Manila with discounts, so the systems under pressure are checkout integrity, pay-rate completeness, and per-store assortment forecasting.

## Questions to ask engineering leadership

- Checkout failure shape: when the home screen loads and checkout fails, which dependency is isolated, and does the status page name the affected component within minutes? Weak answer: a general outage notice with no component named.
- Recovery reconciliation: after a frozen-checkout incident, how are duplicate orders, duplicate charges, and orphaned restaurant or rider tasks counted and cleared? Metric: duplicates per 1,000 attempted checkouts during the incident window. Weak answer: support tickets as the only count.
- Repeat incidents: what changed after the November 21 order incident, and did the December 27 failure share a component? Weak answer: two postmortems with no shared action list.
- Seattle rate table: is the 2027 pay table staged with the per-mile field open, and what happens to January 1 offers if the city publishes late? Weak answer: a manual adjustment promised later with no record design.
- Assortment widening: for slow categories such as books, what sell-through per store per week keeps a title in a dark store, and who sets that bar? Metric: share of variants with zero sales in 30 days by store. Weak answer: a national range copied to every store.
- New-market density: in a launch city, what orders per rider per hour and outlets per neighbourhood mark the point where discounts can come down? Weak answer: merchant count alone.

## Numbers to carry into the room

- DoorDash outage, reported Dec 27, 2026: problem reports climbing from 3:12 p.m. Eastern, acknowledged 3:32 p.m., cause found 3:52 p.m., resolved 4:19 p.m.; 47 minutes acknowledgement to resolution; more than 900 tracker user reports; cause undisclosed. Prior incident Nov 21, 2026, close to an hour, database connection issue per company.
- Books on quick commerce, reported Dec 28, 2026: Penguin Random House India, quick commerce under 15 percent of online business, at least half of its quick commerce book sales estimated incremental; Zepto book gross merchandise value nearly tripled year on year, no value disclosed; Blinkit showed six Penguin and five HarperCollins titles; Instamart 50,000 stock keeping units, average order value Rs 527 to Rs 700 in the March 2026 quarter, about 33 percent.
- Blinkit 2026 in a Blink, reported Dec 28, 2026, company figures: Delhi 3,093,406 LEGO blocks, Ghaziabad 180,357 lipsticks, 63 percent of school maps ordered after 9 p.m.; selected city figures, no national report.
- ShopeeFood Philippines, launched Dec 21, 2026, company figures: more than 1,500 merchants, over 4,500 outlets in Metro Manila, about three outlets per merchant; Greater Manila Area expansion from Q1 2027; fifth Southeast Asian food delivery market; rider recruiting through 2027, independent contractor model, no rider count.
- Amazon and Walmart speed, summary Dec 26, 2026, company figures: Amazon more than 1.5 billion same-day or overnight items for Prime members in Q3 2026; Walmart under-30-minute delivery in 38 United States markets in Q2 2026, fast delivery use up 48 percent year on year; cost ranked first by 36 percent of adults and speed by 23 percent across eight markets (MetaPack and Retail Economics).
- Seattle pay floor: 2027 per-minute $0.48 and per-offer $5.54 from Jan 1, 2027; 2027 per-mile amount not yet determined on the city page checked Dec 28, 2026; 2026 rates $0.47 a minute, $0.80 a mile, $5.34 an offer.

## Watch list

- Dec 31, 2026: Indonesia final delivery pay rules due; check percentages, waiting calculation, and whether food orders carry a minimum.
- Dec 31, 2026, 8 to 11 p.m. India time: New Year's Eve peak against Redseer's projection of more than 17 million quick commerce orders.
- Jan 1, 2027: India prior-price and sponsored-label rules take effect; Taiwan delivery pay floor takes effect; Seattle 2027 figures take effect with per-mile amount still unpublished at Dec 28 check.
- Jan 1 to Jan 2, 2027: Spain second rider stoppage; watch for mileage talks or inspectorate findings before it.
- Jan 8, 2027: New York deactivation case joint plan due; Delivery Protection Act signing still pending in reporting checked Dec 28.
- Q1 2027: ShopeeFood Greater Manila Area expansion; watch named cities and rider numbers.
- March 2027: Blinkit target of more than 3,500 dark stores.
