# Advisor brief format

Iftikar advises engineering leadership in last-mile delivery, with a focus on quick commerce. The daily output serves two readers. The public edition teaches engineers who are new to delivery systems. The advisor brief, delivered with the draft and never published, prepares Iftikar for leadership conversations.

## Advisor brief, delivered with every draft

### The day in one paragraph

The single most important development, what changed, and why leadership should care this week.

### What to learn today

One mechanism explained at advisor depth: the problem, the production approach, the trade-offs, the failure modes, and the metrics that prove it works. This section goes deeper than the public Learn piece and names the papers and posts behind it.

### Questions to ask engineering leadership

Five to seven questions drawn from the day's material. Each question names the decision it probes, the metric that answers it, and the weak answer to watch for. Examples of the form:

- Dispatch: which objective weights does the assignment optimizer carry today, who owns them, and how often do they change by store, zone, and hour?
- Fulfillment: what is the pick and pack time at the 90th percentile by store, and which stores miss the budget first at peak?
- Inventory: how are oversells prevented at cart and at payment, and what is the substitution rate when prevention fails?
- People: which time base does rider pay use, engaged time or logged-in time, and what would each classification rule change in the app?
- Cost: what is cost per order by lane, split into picking, riding, incentives, and support, and which lane moves first when volume doubles?

### Trade-off table

The day's central trade-off in plain rows: the options, what each gains, what each costs, and the condition that flips the choice. Batching against speed, store count against order density, employed riders against contractor riders, built dispatch against provider platform.

### Numbers to carry into the room

The verified figures from the day's sources, each with its base and source label. Company figures marked as company figures. Reported figures marked as reported. No number without its denominator.

### Watch list

Developments with a date attached: regulation effective dates, earnings calls, store network milestones, conference talks, hiring program deadlines. Each item states what would confirm or close it.

### Reading queue

Three primary posts or papers, ordered by advisor value, each with one line on the decision it informs.

## Rules for the brief

- The brief is private working material for Iftikar. It never enters `content/` and never publishes.
- Every claim carries its source label: primary engineering post, company figure, reported, job posting signal, or practitioner claim.
- Advice stays at the level of questions, trade-offs, and evidence. The brief does not invent a client's numbers, stack, or constraints. Where a recommendation needs client data, the brief names the data to request.
- Regulation items state jurisdiction and effective date. The brief flags where legal counsel must confirm before leadership acts.
