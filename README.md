[Sebastian Guo](https://github.com/SebGuo) &nbsp; / &nbsp; **M03** &nbsp; / &nbsp; Commercial strategy &nbsp; / &nbsp; [Case study](https://sebguo.github.io/cases/m03/) · [Portfolio](https://sebguo.github.io/)

# Commercial Strategy & Investment

**Investment prioritisation, budget allocation and incremental revenue across international events and market pilots**

**[Live dashboard ↗](https://sebguo.github.io/event-commercial-analytics/)** · [SQL calculations](sql/review.sql) · [Post-event results](results/review.csv) · [Cost ledger](results/spending.csv)

[![Eight-event investment analysis, trading activity and costs](dashboard-preview.jpg)](https://sebguo.github.io/event-commercial-analytics/)

Which events merit another round of funding once we account for existing customer activity, staff travel and dependence on large accounts?

**MEXC responsibilities and results.** Managed €160,000 excluding staff travel. Negotiated 15% savings with 15 suppliers. Separately, a playbook adopted in five countries reduced delivery time by 35% and costs by 20%. The two cost measures have different baselines.

**Jan 2025 – Jun 2025** · Eight events in Spain, France and the UAE · €160,000 planning budget before travel · Separate five-city pilot · Synthetic records

**Cost comparisons.** Supplier discounts, overall cost reductions and shorter delivery times use separate baselines. The model illustrates how to evaluate a renewal. It cannot verify historical savings or establish what caused them.

## Supplier renewal review

[Reconciliation by category](results/supplier_review.csv) · [Python calculation](supplier_review.py) · [Renewal checklist](renewal.md)

The reconstructed ledger puts venue payments €155.78 above approvals across eight events. Catering has the largest single excess (€92.37 at E4). Check the venue contracts for recurring charges and reconcile the E4 invoice before agreeing new terms. A difference at settlement alone cannot establish supplier fault.

## Executive summary

**Revisit the Dubai renewal terms and extend the pilot before expanding.** The Dubai case generated substantial fees, but the estimated change against the comparison benchmarks fell short of cost.

| Evidence | Decision | What would change it |
|---|---|---|
| Dubai estimated change of €12,369 against €43,286 in costs | Renegotiate scope and price before renewal | A revised plan covers full cost under conservative assumptions |
| Six pilot sessions reached day 30, each with fewer than 20 comparable established guests | Defer city rankings | More mature sessions with comparable samples |
| A few large clients can drive returns | Repeat the analysis without the top 1% and 5% | Consider expansion if both scenarios still cover cost |

[Incremental impact](results/impact.csv) · [Cost ledger](results/spending.csv) · [Scheduling analysis](results/schedule.csv)

## Business context and data sources

This portfolio study draws on my experience running European community events and international conference programmes. The public dataset is generated. It uses reported operating benchmarks for eight events, 1,200+ visits, 85% attendance and 40% registration among prospects. Specific dates, headcounts, transactions, vendor quotes, controls, exchange rates and resulting decisions are illustrative. No company exports or identifying customer data are included.

**Jan 2025 – Jun 2025.** The eight events in Spain, France and the UAE carried a combined planning budget of €160,000 before staff travel. All eight reached D30 by 30 June. The five-city meetup pilot began in March and is tracked separately. The 40% conversion rate uses only attendees who had no platform account when they arrived.

The [Jul 2025 – Dec 2025 UK growth study](https://github.com/SebGuo/exchange-growth-analytics) examines digital acquisition and channel profitability. Its accounts, budgets and revenue are independent of this study.

## Commercial performance

### From attendance to first paid trade

Track check-in, platform registration and first paid trade separately. The registration denominator includes only prospects at check-in. D1, D3, D7, D21 and D30 follow the event date. The UK study instead measures trading retention from first paid trade. Both exclude waived volume and keep pending VPN checks separate from confirmed abuse. No cross-project identity matching is assumed.

- **Scope.** Four regional Barcelona events at €10k and four major events at €30k produce a €160k planning baseline before staff travel. The public schedule retains 16 of 85 potential pilot slots from March through June. London meets Tuesday evening and the other four cities Wednesday evening, local time. English is shared, with local languages as listed. The 28 European source markets are supplemented by Dubai as a host and local source. Event dates are scenario dates, including conference side events.
- **Attendance.** The eight events contain 1,275 visits from 1,500 RSVPs. Of 500 guests without an account on arrival, 200 registered. These gross inputs are calibrated before review. No-shows are included only in RSVP counts. Channel tags combine campaign country and channel. Guest home, host location and economic owner are independent.
- **Review.** Only clear and VPN-passed visits enter the screened view. Pending, failed rechecks and confirmed abuse remain in the audit file and incurred costs remain in full. Screening flags are assigned for illustration. VPN use alone does not establish abuse.
- **Time.** D0 is the local event date. D1, D3, D7, D21 and D30 use elapsed calendar days. Registrations through first paid trade are cumulative. Active means a fee-bearing trade on the exact day. Repeat trading uses new traders with an earlier first paid trade still under observation. A subsequent visit ends prior personal activity attribution, including when a later review is pending. No fee is credited twice. A missing checkpoint is immature. June 30 is the cutoff. The bridge follows unique first screened meetup visitors for 30, 60 and 90 days into conferences or private events, excluding incomplete windows.

### Campaign timing and paid activation

[Fee SQL](sql/fees.sql) checks each fill against a pair-specific UTC interval, including its start and excluding its end. Overlapping records waive a fill once. Gross personal volume equals eligible volume plus excluded volume. Only eligible fills enter fees, payouts, personal and network rankings, comparison paths, active trading and retention. Network figures stay separate. A guest trading two pairs can have both kinds of fills.

The [activation audit](results/first_paid.csv) compares first observed execution and first eligible execution for screened prospects. For example, E5-36 first traded on D2 and activated on D10. A blank paid date means no qualifying fill was observed. Repeat trading requires a strictly earlier paid day. The denominator for exact-day activity is screened, still-attributed visits including prospects. This differs from retention measured since first paid trade.

The [four pair windows](data/promotions.csv) are illustrative. The scheduler checks all local calendar days D−14 through D0 for any overlap across listed pairs, using the host time zone. The build stops for a formal conflict and omits conflicting recurring slots before assigning guests and costs. [69 unused slots](results/skipped.csv) assume no rescheduling. D1–D30 overlaps are warnings. [Schedule](results/schedule.csv) displays calendar exposure even beyond the measurement cutoff, subject to calendar coverage. [Pricing](results/pricing.csv) records actual excluded amounts in the example. Under Scenarios, input the fraction of gross notional waived, not a fraction of customers.

## Operating costs and resource allocation

### Budget, supplier costs and staff travel

- **Expenses.** Local claims use EUR, GBP or AED. Rates are illustrative EUR per unit. The ledger records USDT amounts and a settlement route. Approved EUR and settlement EUR can differ. The OTC label uses a case threshold. Per diem is €100 per staff day, rooms capped at €200 per staff night, with meals and transportation separate. Local staff incur no travel in this case. Guest accommodation uses one PBW night and two at other major events. Full cost excludes unpriced internal labour. Fifteen suppliers and procurement, cycle-time and cost baselines are constructed to illustrate the reported 15%, 35% and 20% changes. Do not add savings rates.

[Monthly audit](results/monthly_audit.csv) compares the prior and event calendar months, including generated December history for January guests. Personal and network volume use distinct thresholds. VIP begins at 50M and 500M USDT respectively. VVIP uses strictly above 100M and 1B as illustrative settings in [extensions.py](extensions.py). The original invitation segment is separately supplied. Only eligible volume enters the monthly amounts. Guest overlap uses intersection over union. The waived-to-paid cohort requires complete D30 follow-up with no intervening visit and a waived-only first trading day in the event window.

### Revenue after partner payouts

- **Economics.** Filled futures notional is already leverage-adjusted. Standard gross fees are 4 basis points. Zero-fee personal activity has no payout or fee. Direct retains 100% and KOL or BD retains 40% after one payout. Network volumes are separate illustrative books. They never enter personal revenue or event ROI. Tiers are supplied labels. The 50M personal and 500M network monthly USDT benchmarks normalise the 14-day ranking. Eight hosted seats and VVIP priority are case assumptions. No actual VVIP or ticket cutoff is inferred.

## Investment performance

### Incremental revenue and comparison groups

[Impact SQL](sql/impact.sql) uses non-overlapping partner books outside the guest ledger. The external book benchmark is 30 times its pre-period daily mean plus an illustrative 2% drift. Personal and network fee changes combine before subtracting expenses once. Standalone network ROI allocates costs by comparable KOL count divided by screened visits. Never add ROI percentages. The sensitivity test ranks by D1–30 personal plus network retained fees and removes the top fraction rounded up, keeping costs fixed. A minimum comparison sample of 20 is a display guardrail, not a significance test.

- **Incrementality.** D1–30 personal fees less 30 times average daily fees on D−30 through D−15, minus the same change for a generated comparison path sharing its guest's volume scale. The 14 days immediately before attendance are excluded. Comparison includes screened established accounts with uninterrupted follow-up. For these records partial ROI equals adjusted change less all costs, divided by all costs. The controls are constructed, not independently matched humans. Selection, outliers, prior events and market shocks can dominate. A live evaluation would require genuine controls, pre-trend checks and uncertainty estimates.

### Renewal criteria and concentration risk

1. **Separate turnover from the case for renewal.** The Dubai example shows €503,591 of retained personal fees. For established accounts with full follow-up, the adjusted personal change is €47,619. External partner books add a negative €35,251 against their assumed benchmark. Combined change of €12,369 falls short of €43,286 in expenses. The two populations and comparison methods differ.
2. **Protect the pilot from premature rankings.** Only six meetup sessions have a full D30 window. All have fewer than 20 established, comparable guests. Track reach, repeat attendance and paid activation before making city-level return claims.
3. **Check concentration before expanding.** Compare full-cost ROI with the same calculation after removing the largest 1% and 5% of contributors per event. A small number of private clients can drive most of the result.

## Market development and operational planning

### Five-city pilot and pricing

The Mar 2025 – Jun 2025 pilot opens Barcelona and Madrid in March, Paris in April, London in May and Munich in June. This rollout order is an example. Tuesday evenings apply in London and Wednesdays elsewhere. All 85 possible city-weeks reconcile to 26 pre-launch, 12 held back in major-event weeks, 14 removed by travel rotation, 17 additional promotion exclusions and 16 sessions held. A slot has one primary reason. Adjacent ISO weeks operate at half launched capacity rounded down, minimum one slot, before the promotion check. Pilot costs include a €90 local host allocation within each event budget. €5 per screened prospect reaching a first paid trade is charged once as a redeemed reward. Survey responses, follow-up, planning delays and supplier delays are generated illustrations. NPS is the percentage scoring 9–10 less the percentage scoring 0–6.

Select **Meetup → Channels** to compare local email, social posts, street posters and VIP or KOL referrals. A local email targets an existing account in the approximate city region. Only a city label is stored. The region does not establish residence or eligibility. A public RSVP needs no trading history. RSVP, physical attendance and exchange account creation are distinct outcomes. Contact and impression totals are unavailable, so channel conversion starts at RSVP.

### Scheduling, weather and execution risks

[Weather observations](data/weather.csv) contain historical daily low and high temperatures in °C from the historical weather service, using Palma for Mallorca. These are observations on illustrative dates. The city comparison uses the same 122 days from March through June for each pilot city. Comfort equals ten times the fraction of days with highs between 16 and 27°C inclusive. This is a retrospective planning proxy. It cannot establish weather effects on attendance.

- **Planning.** City scores combine historical temperature and illustrative ratings weighted by audience and conference fit (20% each), flights and comfort (15% each), affordability and local presence (10% each), history and delivery (5% each). Refresh cost and flight quotes before use.

### Venue and materials handoff

For Paris I supported venue planning, layout questions and event materials. I also coordinated materials across European markets. The following checklist reconstructs how I would connect those decisions to the cost ledger.

| Checkpoint | Delivery decision | Cost or measurement control |
|---|---|---|
| Before booking | Walk the route from entry to check-in and meeting areas. Confirm capacity, access times and setup labour. | Compare like-for-like quotes including setup and teardown. Record the cancellation deadline. |
| Before dispatch | Check local copy, print dimensions, receiving contact and delivery cutoff. Compare local print with cross-border shipping. | Assign one shipment ID. Split a shared cost across events once, with a documented allocation rule. |
| Before doors open | Scan each channel QR code on two devices. Verify that staff can distinguish returning guests from new registrations. | Test the destination and source tag. Exclude staff scans from the funnel. |
| After the event | Match supplier invoices and returned inventory to the brief. Record late changes. | Reconcile actual costs, then wait for the full paid-trade observation window before renewal. |

A late venue change can invalidate both a printed map and the link behind its QR code. Retest the link before ordering a reprint and record any rush fee separately.

## Methodology and implementation

### Decision limits

The illustration uses simplified synthetic trades and one campaign calendar across markets. Market-specific products, exceptions, actual collected fees and real cancellation records require separate verification. Invitation labels are illustrative. Monthly grades are recalculated separately. Actual ticket entitlements and actual vendor or account records are not included. Scenario changes can regenerate unrelated amounts. Do not compare versions as if they were a controlled policy experiment.

For a real implementation, load authorised, pseudonymous tables in a separate private environment. Keep real records outside this public project. Reconcile identity, partner ownership, eligibility and exchange rates before interpreting results.

### Dashboard guide

Download the repository and open **index.html** in a browser. The report works offline and contains its own data. GitHub's file viewer shows HTML source.

Start with **D0–D30**, then select **Conference** and a city. Use **Incrementality** to compare adjusted and observed results. Export table downloads the visible tables as CSV blocks. The meetup bridge and planning scenarios have their own scope.

Overview and D0–D30 share a checkpoint chart. Switch between activity, fees and first paid trades. Hover, tap or tab onto a marker for its value and event count. Points are spaced by checkpoint, not elapsed time. The cost ring splits full cost into delivery, guest hospitality and staff travel. Motion respects reduced-motion preferences.

### SQL, Python and reproducibility

Use Python 3.10+ with IANA timezone data (install tzdata if missing) with SQLite 3.30+ and optionally Node 18+. No packages or credentials are required. Run in a fresh copy. The build regenerates public CSVs and HTML, replacing any changes in those files.

```sh
python3 build.py
python3 test_case.py
node test_dashboard.js
```

[build.py](build.py) generates seeded records and loads SQLite in memory. Keep data/weather.csv in place. Daily trading rows are regenerated on each run. [template.html](template.html) holds the interface. The Node smoke test exercises the embedded script with a minimal document stub. It does not test pixel layout or actual browser downloads.


### Try the analysis

[Watch a 30-second example](https://sebguo.github.io/agent-skills/media/growth-autopsy-pro.mp4) · [Separate audience mix from conversion changes on Agensi](https://www.agensi.io/r/SEBASTIANXYGUO?to=/skills/growth-autopsy-pro&utm_source=gh_m03_en_growth1)

I sell these tools and may earn a commission on qualifying purchases through my Agensi links.
