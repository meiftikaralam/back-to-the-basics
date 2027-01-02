# Advisor brief, Jan 2, 2027 (private, never publishes)

## The day in one paragraph

India's quick commerce gap got priced twice on January 1, 2027. Swiggy closed down 6.87 percent after Zepto's Rs 444.36 crore placement, and Jefferies put Instamart's take rate near 28 percent of net order value, 7 to 8 points below Blinkit, which is the structural reason a rival's funding hurts Swiggy more. Meesho's Valmo network is now an explicit volume risk for Delhivery and Shadowfax, with leg-by-leg buying at low-Rs-40s cost per order against Rs 48 to 51 outside. Rules keep landing: Tennessee delivery insurance from January 1, Malaysia gig minimum income prioritised for 2027, Indonesia drafting platform wage and social security rules while its delivery tariff rule still has no issuance found, and Indonesia enforcing truck overload rules. Spain's strike ended with no verified turnout.

## What to learn today

Take rate is the budget every other system spends. At 28 percent of net order value against about 35 to 36 percent, two networks with the same picker, rider, and rent costs per order have very different room for discounts, incentives, and support. The engineering levers that move take rate are fee design, advertising load, assortment mix toward higher-margin categories, and order density, because density cuts rider cost per order without touching price. When leadership talks about matching a rival's discounts, the first question is which take-rate line pays for it.

## Questions to ask engineering leadership

- Take rate: what is take rate by city and category today, split into product margin, delivery and handling fees, and advertising, and which line moves first under discount pressure?
- Density: at what orders per store per day does a dark store cover rent, staff, and rider cost at current take rate, and how many stores sit below that line?
- Insourcing: which delivery legs are bought from outside couriers today, what does each leg cost against an in-house partner network, and where do handovers lose parcels?
- Insurance periods: can the app prove, for any crash minute, whether a driver was logged on, eligible, en route to pickup, or delivering, and how long are those timestamps kept?
- Pay formula audit: if a regulator asks for distance, deductions, and rate applied on a trip from six months ago, can the system produce all three from one record?
- Premiums: if social security is charged per trip, per logged-on hour, or per month, which data does dispatch need to supply, and what does each choice do to rider supply at peak?
- Truck capacity: is booked freight capacity checked against legal vehicle weight before loading, or only after a weighbridge ticket?

## Trade-off table

| Choice | Gains | Costs | Flips when |
|---|---|---|---|
| Match rival discounts | Order share held | Take rate spent, losses widen | Density gain covers the discount |
| Buy delivery leg by leg | Lower cost per order | More handovers, harder tracking | Handover loss rate eats the saving |
| Platform insurance backstop | Claims covered from first dollar | Premium cost on every logged-on minute | Driver policies reliably cover delivery |
| Job plus distance pay floor | Simple formula, distance paid | Distance proof and audit burden | Distance data cannot be trusted |

## Numbers to carry into the room

- Swiggy Jan 1, 2027: close Rs 188.13, down Rs 13.87 or 6.87 percent from Rs 202, previous close as base; intraday fall about 8 percent. Market reporting.
- Instamart take rate about 28 percent of net order value, 7 to 8 percentage points below Blinkit, implying Blinkit near 35 to 36 percent. Jefferies analyst figures.
- NIQ: quick commerce 80 to 85 percent of metro e-commerce fast-moving consumer goods value, 73 percent of metro shoppers use it, average order Rs 405 metro and Rs 407 non-metro, about $4.50 at Rs 90 to the dollar. Survey and measurement estimates.
- Valmo: 66 to 67 percent of Meesho shipments July to September 2025, cost low Rs 40s per order against Rs 48 to 51 outside, more than 18,000 partners, four or more handovers. Analyst estimates and reported figures; Meesho has not disclosed the current split.
- Tennessee from Jan 1, 2027: $50,000 / $100,000 / $25,000 liability minimums in availability and service periods, company backstop, written disclosure. Law in force, legal counsel to confirm coverage.
- Malaysia: RM160 million government and Grab package starting 2027, about $38 million at RM4.17 to the dollar; median delivery rider income up to RM100 a month higher, projection. Rate not yet set.
- Indonesia ODOL trial Nov 13 to Dec 10, 2026: 124,691 violations, 64,230 load capacity (about 52 percent), 51,135 documents (about 41 percent). Transport ministry figures.
- Amazon Bondurant, Iowa: 7.5-mile radius, 5-pound limit, up to five drones airborne and 200 flights a day expected. Company figures.

## Watch list

- Jan 4, 2027: Bondurant city council meeting; sound study status for the drone hub. Jan 4-5, 2027: DoorDash answers to lawmakers on the Instacart deal due.
- Jan 8, 2027: New York City deactivation joint case plan due; Jan 13 hearing; Jan 17 start for services outside the injunction.
- Indonesia: delivery tariff regulation issuance after the missed Dec 31, 2026 deadline; implementing rules on platform wages and social security under Law No. 27 of 2026.
- Malaysia: minimum income rate and formula finalised early 2027, then ministerial order.
- Spain: verified strike turnout, company response to retaliation allegation, any new strike dates.
- Zepto: further placement tranches toward Rs 1,602 crore; Meesho: any disclosed Valmo share or volume shift figure.

## Reading queue

- Tennessee House Bill 2175 record, for period definitions and disclosure duties: https://wapp.capitol.tn.gov/apps/BillInfo/Default?BillNumber=HB2175&GA=114
- Valmo explainer with analyst share and cost figures, for leg-buying economics: https://www.buzzlab.in/post/valmo-courier-meesho-sellers
- Des Moines Register on Bondurant, for siting conditions beside launch engineering: https://www.desmoinesregister.com/story/news/local/2027/01/01/amazon-drone-delivery-bondurant-iowa/93439527007/
