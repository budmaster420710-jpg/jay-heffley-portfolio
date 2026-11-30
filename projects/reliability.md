# Reliability & security

I want to know what an app does when something breaks, not just how it looks on a good day.

## Keeping the sites available

The Mac dashboard checks a page's expected content separately from its video. An MP4 needs to return video bytes; streaming is checked against its playlist and selected segments. Two failed checks on a working connection count as an outage. A further failure doesn't create another alert, and the first recovery closes the incident. An offline Mac isn't evidence that a website is down.

[Watch the dashboard run](usage-dashboard.html#demo). The recording shows actual public checks first, then labeled failure, recovery, and offline simulations.

## The browser protections I checked

- **GC Field Estimator:** Both public deployments restrict which resources the browser can load, block framing, and keep unnecessary permissions off while allowing the measuring features. Jobs are saved in the browser; that doesn't mean they are encrypted at rest. The portable backup is encrypted. The pricing API has a browser-origin restriction, not user authentication.
- **Portfolio:** A page-level policy restricts assets to this site. The server now also blocks framing, limits cross-site referrer details, and turns off camera, microphone, location, and browser payment access. Videos are hosted here, not on the apps they show.
- **Hollowmouth House and Code Auditor:** The public sites now restrict framing to their own origin, limit cross-site referrer details, and turn off unused camera, microphone, and location permissions. I did not apply a blanket script block or retest payments or signup.
- **PsychBot:** Chat talks to the local Ollama model. OriginalVoice's online speech and dictation are separate. The reliability preview defaults to text and asks before sending text or audio to a speech provider. Its saved text is restricted to the Mac account by default, not encrypted.

[Read the public header smoke check](../tools/check_public_headers.py). This small test checks five hosts; a pass does not prove the sites are free of bugs or that every user journey works.

## Where I’d go next

1. Test the estimator on an actual phone from measurement to the saved customer PDF, then measure time and accuracy on one real job.
2. Test a backup restore into a clean browser and document the difference between on-device storage, encrypted export, and account access.
3. Confirm the live auditor and publishing workflows with harmless examples. Inventory required scripts before tightening any broader loading policy.
4. Verify the PsychBot voice path and recovery on the packaged preview before making it the daily app. Keep the known working OriginalVoice build available.
5. Add an independent uptime check when coverage is needed while the Mac sleeps. The current dashboard is deliberately a local monitor.
