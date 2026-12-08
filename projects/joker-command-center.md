# Joker Command Center

## Start here

Read the write-and-read-back test. The project runs locally; there is no public dispatcher. [View the project page](joker-command-center.html).

**Status:** Private Mac preview; original experiment documented below

A local workspace for coordinating AI-assisted tasks and reviewing what each step produced.


## Security Center: one Mac check, then the explanation

The current private Mac preview opens on **Check this Mac**. The read-only result stays on that screen; details and extra tools are available by choice. A check that couldn't run is not presented as a pass. The older Command Center used Ollama-backed task routing. The newer preview's draft workflow uses a dedicated local model engine and keeps human approvals separate from AI suggestions.

- The updated desktop shortcut, real Mac check, summary, details, and return to the simple screen passed on one Mac.
- On the preceding preview, Stop ended the dedicated helper without saving a draft. ClamAV and YARA-X detected their harmless samples and did not flag the ordinary control.
- Packaged 18D (revision 13) grouped eight fictional renames into one review alert in a 30.33-second sample. After Pause, one additional rename left the original alert and sample unchanged for 32 seconds. [See the silent demonstration](joker-command-center.html#folder-watch-demo).
- A relocated copy passed local signature verification and 74 offline checks from an empty test home on the same Mac. A clean Mac installation is still unverified.

This is not a public installer, whole-Mac antivirus, or verified Windows or mobile product.

## 19A: diagnostics and controlled recovery

The private preview distinguishes checking a bundled dependency from running a scan. It checks local activity records and can back up or restore one display preference with explicit permission, authentication, and read-back. It does not change security settings or automatically restart a monitor.

The first 19A package hid its Diagnostics button under an expanding log. The rebuild puts the controls above the log; they were visible and usable in the signed Desktop package. On the development Mac, that package passed 74 offline checks, 11 native worker checks and five scanner fixtures. These fixtures do not prove comprehensive detection.

A clean macOS installation, actual sleep/wake, and extended packaged monitoring remain open. [Watch the silent, captioned diagnostics recap](joker-command-center.html#diagnostics-19a).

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

Check installation on a clean Mac or fresh macOS guest before expanding the pilot. Folder watch is opt-in, works only while Joker is open, and checks direct file metadata. It does not identify malware.

**Skills:** Human approval gates · read-back verification · isolated prototypes

## Tools and topics

Python, Ollama, Task routing
