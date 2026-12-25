# Comparable company valuation

**Investment research · Illustrative model**

## Research question
How does the revenue multiple affect implied equity value?

## Visual analysis
![Scenario analysis](scenario-chart.svg)

## Method
Apply assumed enterprise value to revenue multiples to fictional revenue of 100m, then subtract debt of 30m and add cash of 10m. The calculation and assumptions are in [model.py](model.py). Run `python3 model.py` to print the scenario values.

## Interpretation
Compare the scenarios to identify the sensitivity of the result to the stated assumptions. Values are illustrative and do not represent investment performance.

## Limitations
No minority interests, leases or other claims. Multiples are assumptions, not market observations. This educational example is not investment advice.

## Research interpretation

**Working view.** Revenue multiples require an enterprise-to-equity bridge and comparable business economics.

**Evidence and calculation.** With fictional revenue of 100m, debt of 30m and cash of 10m, a 4 times EV/revenue assumption implies 380m of equity value.

**Counterargument.** Growth, margins, lease treatment and minority claims can invalidate a peer multiple.

**Decision and monitoring.** Reassess the peer set when margins or revenue recognition differ materially.
