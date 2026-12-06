# Joker Command Center

## Start here

Read the write-and-read-back test. The project runs locally; there is no public dispatcher. [View the project page](joker-command-center.html).

**Status:** Private Mac preview; original experiment documented below

A local workspace for coordinating AI-assisted tasks and reviewing what each step produced.


## Security Center: one Mac check, then the explanation

The current private Mac preview opens on **Check this Mac**. The read-only result stays on that screen; details and extra tools are available by choice. A check that couldn't run is not presented as a pass. The older Command Center used Ollama-backed task routing. The newer preview's draft workflow uses a dedicated local model engine and keeps human approvals separate from AI suggestions.

- The updated desktop shortcut, real Mac check, summary, details, and return to the simple screen passed on one Mac.
- On the preceding preview, Stop ended the dedicated helper without saving a draft. ClamAV and YARA-X detected their harmless samples and did not flag the ordinary control.
- A native folder test alerted on a burst of fictional changes; a repeat in the packaged app ended before its result. Packaged cadence is not yet verified.

This is not a public installer, whole-Mac antivirus, or verified Windows or mobile product.

## Why I built it

I wanted a controller for the language models I use on my Mac. I wanted help with coding and organizing files, but I didn't want a model deciding on its own what to run or move. The point of Joker Command Center is to make each proposed step visible, reviewable and easier to stop.

## What I built

A local experiment with task routing, Python, and Ollama-backed workers. The portfolio covers the workflow and verification concept, without publishing private machine settings or task history.

## A decision I made

Keep a reviewable trace of what was asked and what was produced, so the operator has evidence before trusting the output.

## What I can show

An actual local project workspace exists; there is no public service endpoint or production reliability claim.

## Known limits

No public installer or live job dispatch is provided. Local-only capabilities are not a product promise.

## What went wrong and what changed

### An automation saying “done” isn’t proof it did the work

- What I changed: I separated the proposal, human approval, writing the result, and a read-back check in the prototype.
- How I checked: A saved test artifact was read back and its size and fingerprint were checked. The original workspace was left unchanged in that test.

### A normal filename could be rejected by the prototype

- What I changed: I fixed how the workflow accepted safe file paths and made pending approvals survive a restart.
- How I checked: A focused filename regression test was added. The approval-to-review backend flow passed with the actual local model. The GUI was not retested in that run.

## What I’m still solving

Repeat the packaged folder test and check a clean Mac installation before expanding the pilot.

**Skills:** Human approval gates · read-back verification · isolated prototypes

## Tools and topics

Python, Ollama, Task routing
