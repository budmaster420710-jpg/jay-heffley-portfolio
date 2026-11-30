# GC Field Estimator

**Status:** Live app

Turn a job measurement into a material list and a customer-ready quote while you’re still on site.

## Where to start
1. Open the live app or watch the recorded walkthrough below.
2. In Measure, choose Drywall and enter a fictional area or follow the photo example.
3. Add work, check the material prices, then preview the PDF. Use a fictional job if you are just trying it.

## The problem

On job sites, measurements can end up on scraps of paper and the actual quote gets written hours later. I wanted one workflow for the measurement, quantities, labor and customer handoff.

## What I built

An installable web app that turns a measured area or a calibrated photo into a trade-specific estimate. The three-step workbench separates measurement, pricing, and customer preview. It supports fixing line items, local job records, accountant CSVs and encrypted portable backups.

## A decision I made

Keep jobs in the browser so the workflow does not depend on a login or a network connection. Keep the tools-to-bring checklist out of the quote, and explicitly mark incomplete prices so a partial total does not look like a final bid.

## What I can show

I exercised the current workflow on the two hosted versions. The prerecorded walkthrough uses the real app and a sample drywall job. A saved test quote’s PDF and accountant CSV matched the same total.

## Known limits

Photo measurements are approximate and should be checked in the field. Checked material prices are entered manually; retailer checkout and live pricing are not connected. Apple RoomPlan file import is supported; direct Apple LiDAR scanning is not shipped in the web app.

## What went wrong and what changed

### Putting everything on one screen made the quote easy to lose

- What I changed: I split the work into Measure, Review & price, and Preview & save. My Jobs, Backups, and Learn are outside the quote.
- How I checked: I saved and reopened a sample job on both hosts and switched screens without losing the draft.

### A partial price looked too much like a finished bid

- What I changed: I made missing prices explicit and added a customer preview. It labels the draft, keeps the tools checklist out, and hides internal costs unless I include them.
- How I checked: An incomplete and a finished estimate could have the same dollar amount, but only the incomplete one was marked as a draft. In the new video, the real PDF and accountant CSV both totaled $135.95.

### The walkthrough froze for some viewers and later showed the old layout

- What I changed: I cut a new version from the real app, kept one player, and published a separate streaming format alongside the MP4. The portfolio hosts its own copy.
- How I checked: I checked the video on both deployments, including seeking into the room-scan section. The earlier blank local preview taught me to send a working HTTPS link instead.

## What I’m still solving

I still need to test Print / Save PDF from an actual iPhone Home Screen install, not just a narrow desktop browser. Retailer pricing and checkout are not connected. Direct LiDAR scanning is in a separate iOS prototype.

**Skills:** Regression testing · PDF/CSV reconciliation · browser media debugging

## Tools and topics

JavaScript, PWA / service worker, Browser storage, Cloudflare Pages, Render

## Interview discussion

What should happen when someone presses “send” before all prices are entered?

## Links

- [Open GC Field Estimator on Cloudflare](https://gc-field-estimator.pages.dev/)
- [Open GC Field Estimator on Render](https://gc-field-estimator.onrender.com/)
- [Prerecorded demonstration](../media/gc-field-estimator.mp4)
