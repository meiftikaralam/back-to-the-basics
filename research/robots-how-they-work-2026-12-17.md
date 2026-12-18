# How the delivery robots and drones work — Dec 17, 2026

A short brief on the systems in the Dec 16 and Dec 17 drafts. Company figures are labelled. Where a number is not public, this brief says so.

## 1. Avride sidewalk robots, Jersey City

Avride said on Dec 16, 2026 that more than 100 of its sidewalk robots now serve nearly all of Jersey City, New Jersey, through Uber Eats, Grubhub, and Wonder. It says the fleet has passed one million deliveries in total, with 180,000 in October 2026, and that about one third of its locations are operationally profitable. These are company figures, not audited in the announcement. Source: [Avride announcement](https://medium.com/avride/avride-completes-first-citywide-robot-delivery-deployment-in-the-u-s-7b2dde38e8d4)

How one delivery works. The restaurant loads the food into a locked compartment in the robot. The robot drives itself on sidewalks and pedestrian areas to the customer. The customer walks out, opens the compartment through the app, takes the order, and closes it. There is no handoff from a person. The robot then drives to the next job or back to base.

How it sees. Avride lists three sensor levels. Lidar, which measures distance with laser light, detects objects up to 60 metres away, day or night. Cameras read colour, so the robot can see traffic lights and tell a regular car from an emergency vehicle. Ultrasonic sensors, which use sound, stop the robot almost at once if something appears right in front of it. The robot cross-checks these sensors against each other before deciding. Avride says it can cross marked crosswalks on its own and yields to vehicles. Source: [Avride delivery robot page](https://www.avride.ai/robot)

Size and limits, company figures. Top speed 8 kilometres an hour, about 5 miles an hour, a walking pace. Range up to 50 kilometres, about 31 miles, on one charge, with a swappable battery. Cargo up to 25 kilograms, about 55 pounds. The compartment fits six large pizzas and five bottles, by the company's example.

Remote supervision. The robot normally drives itself. Avride says a remote support team can help, and can take control, when the robot meets an unusual situation. So autonomous does not mean no humans. It means humans watch many robots and step in on the hard cases. How many robots one operator watches is not stated in the sources read.

The engineering problems here are plain. First, knowing where it is: the robot must match its sensors to a map of sidewalks, crossings, and building entrances, in rain, snow, and crowds. Second, not hitting people: children, dogs, scooters, and wheelchairs move in ways cars do not, so the robot must predict and yield, and stopping too often makes it slow. Third, sidewalk congestion: a robot that stops in a narrow path blocks everyone, so where it waits matters as much as how it drives. Fourth, the handoff: the customer must come out and find it, which works for houses and low buildings and fails for a tower where the customer must ride down forty floors. Fifth, theft and weather: the locked compartment and app opening answer theft, and Avride lists water resistance, but snow on sidewalks and blocked ramps remain a city problem, not only a robot problem.

Not public: cost per delivery, profit per location beyond the one-third claim, failure or intervention rates, and how often a human takes control.

## 2. Wing drones for Tesco, Chorley

Tesco plans a trial flying small grocery orders from its Chorley Extra store in Lancashire, England, to homes within about 3 kilometres. Orders up to 1.25 kilograms. Reports put the plan at up to five drones, weekdays from 9 a.m. to dusk, dozens of orders a day. The trial still needs local planning permission for the drone base at the store. Wing already holds aviation permission to fly in Chorley. Source: [Tesco announcement](https://www.tescoplc.com/tesco-plans-drone-grocery-delivery-trial-in-chorley)

How one delivery works. Staff pick the order and load it at a dedicated operating area at the store. The drone takes off straight up, flies to the home, and does not land. It hovers above the delivery spot and lowers the groceries on a tether, a cable, then releases, pulls the cable back, and returns to its charging pad. The customer picks up the bag after the drone leaves.

How it flies, company figures from Wing's safety page. The aircraft has two sets of motors. Lift motors handle takeoff, hovering, and landing. Separate cruise motors push it forward on a fixed wing, which uses less energy over distance. It climbs to about 150 feet, cruises at up to about 60 miles an hour on a planned route that avoids obstacles and restricted airspace, then hovers at about 25 feet to lower the package. Wing says pilots oversee several flights from a central location; individual flights do not need human control. It uses drone traffic management software to share airspace with other drones, and ADS-B, the aviation location broadcast, to detect crewed aircraft. If a flight cannot finish, the drone can abort and return, or make a slow controlled landing, and Wing staff go to recover it. Source: [Wing safety page](https://wing.com/safety)

Dispatch is the quiet part. The system must decide which orders are light enough, which homes have a clear drop spot, which drone is charged, and in what order to fly, all inside daylight and weather limits. A 1.25 kilogram limit means this is a top-up shop: milk, bread, a meal deal, medicine. It cannot carry a weekly shop.

The engineering problems: safe flight beyond the operator's sight, sharing airspace with other drones, finding a clear drop spot in a garden, noise for neighbours, and weather. Wing says it has completed more than one million commercial deliveries globally, a company figure.

Not public: cost per delivery at Chorley, the price customers will pay, demand, and whether the trial becomes a permanent service. Tesco has not decided that.

## 3. Boston Dynamics Spot with Veho

Boston Dynamics and Veho, a United States parcel delivery platform, said on Dec 15, 2026 that Spot, a four-legged robot, is being tested in residential neighbourhoods around Boston, Massachusetts. Spot carries a parcel from the delivery vehicle to the doorstep while the driver partner makes another delivery or sorts parcels for the next stop. That parallel work is the point. Driver and robot deliver at the same time instead of one after the other. Source: [Boston Dynamics announcement](https://bostondynamics.com/news/boston-dynamics-and-veho-partner-to-bring-advanced-robotics-to-parcel-delivery/)

How it finds the door. Spot does not choose a new path at each house. A human operator maps the path first, keeping it off lawns and flower beds. Spot then follows that mapped path on its own, handling stairs and sidewalks and moving around people, pets, bins, and toys. Boston Dynamics' Orbit software coordinates the robot and the driver, deciding who takes which parcel. Customers can ask for human-only delivery and choose where parcels are placed.

Reporting on the pilot adds two details the announcement does not: a prototype package carrier rated up to 15 kilograms, and a portable staircase for getting Spot in and out of the van, with charging inside the vehicle taking cargo space. Those come from trade reporting, not the primary release, so treat them as reported, not confirmed figures.

The engineering problems: mapping every home's path before the first delivery costs human time; stairs, gates, and dogs differ at every house; getting the robot in and out of a van that was not built for it; and proving the saved driver minutes pay for the robot riding in the van.

Not public: robot count in the pilot, price, delivery volume, success rate, cost per delivery. Driver training is expected in early 2027, with wider deployment later that year, company plans.

## 4. Dark store congestion, in general

No operator in the Dec 16-17 drafts published its internal congestion method, so this section is general and labelled as such. Public teaching and engineering write-ups describe the same shape, and it matches the throughput numbers in the Dec 16 draft, where Instamart recorded 1,192 orders per store per day against an analyst estimate of 1,500 to 2,100 needed for a mature store.

A dark store is a small warehouse set up only for online orders. The congestion problem is simple. Many pickers walk narrow aisles at the same time, all chasing a promise of minutes. If four pickers enter one aisle for overlapping orders, they block each other. The fixes described in public sources are: put the most-ordered items closest to the packing counter, so most picks are short walks; give each picker a route through the aisles that does not backtrack; split a large order by zone, cold, fresh, and dry, and time the parts so they reach packing together; and assign the rider while picking is still happening, so the bag and the rider arrive at the counter at the same time. Order batching, giving one rider two nearby orders, saves trips but adds waiting for the first customer, so it is used carefully in quick commerce.

These are general methods from teaching sources, not confirmed details of Blinkit, Instamart, or Zepto systems. Their real pick paths, batching windows, and congestion rules are not public.

## What is not known, in one place

Cost per delivery is not public for Avride, Wing at Chorley, or Spot with Veho. Return on investment is not public for any of them. Success rates, failure rates, and how often a human steps in are not public. The numbers that are public are mostly company figures: fleet size, deliveries completed, speed, payload, and range. Read them as claims from the company selling the system, and wait for audited or independent numbers before treating any of them as proven economics.
