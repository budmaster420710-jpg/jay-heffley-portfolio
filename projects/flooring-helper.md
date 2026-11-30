# Flooring Helper

**Status:** Earlier prototype

An earlier estimating experiment focused on turning flooring measurements into a purchasing quantity.

## Where to start
1. Read the prototype notes.
2. To try the current related workflow, open GC Field Estimator, choose Flooring and use a fictional measurement.

## Why I built it

Flooring Helper is where GC Field Estimator started. I wanted to turn floor measurements into how much material to buy, including waste and package size. Using it in the field showed me it did not cover enough of the job, so I kept what worked and expanded into a tool for the whole estimate. [See what Flooring Helper became](gc-field-estimator.html).

## What I built

An earlier mobile-oriented estimating prototype. Its dedicated flooring workflow makes it useful to compare with the later multi-trade GC Field Estimator.

## A decision I made

Start with a single trade to learn where the estimating inputs and quantities become confusing.

## What I can show

The project is documented in the workspace; GC Field Estimator is the supported public route for a current estimating demo.

## Known limits

No maintained public flooring interface is linked.

## What went wrong and what changed

### A provisional room could make the order too big

- What I changed: I kept unaccepted room measurements out of the total. A new measurement replaces the old measurement for the same room instead of being added again.
- How I checked: The project’s tests cover acceptance, exclusion, replacement, and removing a room. The web build passed.

### A plausible photo result is not necessarily a good field measurement

- What I changed: I added confidence and repeat-view checks so the app can reject a weak measurement rather than showing a misleading number.
- How I checked: Synthetic geometry and rejection behavior are covered. A physical phone test is still open.

## What I’m still solving

Compare accepted measurements with a tape on real iPhone and Android hardware before relying on the photo workflow for purchases.

**Skills:** State testing · geometry fixtures · rejecting unreliable input

## Tools and topics

Estimating prototype, Web app, Trade quantities

## Interview discussion

Why are measured square feet and the number of packages different?

## Links

- [Try the related flooring workflow in GC Field Estimator](https://gc-field-estimator.pages.dev/)
