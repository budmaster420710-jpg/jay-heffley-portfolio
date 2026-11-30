# GC Field Estimator

**Status:** Live app

Turn a job measurement into a material list and a customer-ready quote while you’re still on site.

## Where to start
1. Open the live app or watch the recorded walkthrough below.
2. In Measure, choose Drywall and enter a fictional area or follow the photo example.
3. Add work, check the material prices, then preview the PDF. Use a fictional job if you are just trying it.

## Why I built it

I started building GC Field Estimator on a jobsite and have used it on my own jobs since day one. It grew out of Flooring Helper. Using that first tool on real work showed me that calculating what to buy was only one part of getting a job ready. I needed measurements, materials, labor and a quote I could actually send.

## What I built

An installable web app that turns a measured area or a calibrated photo into a trade-specific estimate. The three-step workbench separates measurement, pricing, and customer preview. It supports fixing line items, local job records, accountant CSVs and encrypted portable backups.

## A decision I made

Keep jobs in the browser so the workflow does not depend on a login or a network connection. Keep the tools-to-bring checklist out of the quote, and explicitly mark incomplete prices so a partial total does not look like a final bid.

## What I can show

I use the estimator on my own jobs. Separately, the prerecorded walkthrough shows a sample drywall estimate in the real app. The PDF and accountant CSV both totaled $135.95 on that sample; it is a test result, not a measure of time saved.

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

Using the app in the field showed me which steps still send me out of it: re-entering measurements and looking up material prices and stock. Compatible single-room RoomPlan file import works today. I’m working on direct LiDAR capture and AR measurement, and pursuing retailer-approved, store-specific pricing and availability. Cart handoff for pickup would come later if approved. Native capture, retailer APIs and ordering are not live. I also still need to verify PDF printing from an installed iPhone Home Screen app.

**Skills:** Regression testing · PDF/CSV reconciliation · browser media debugging

## Tools and topics

JavaScript, PWA / service worker, Browser storage, Cloudflare Pages, Render

## Interview discussion

What should happen when someone presses “send” before all prices are entered?

## Links

- [Open GC Field Estimator on Cloudflare](https://gc-field-estimator.pages.dev/)
- [Open GC Field Estimator on Render](https://gc-field-estimator.onrender.com/)
- [Prerecorded demonstration](../media/gc-field-estimator.mp4)
