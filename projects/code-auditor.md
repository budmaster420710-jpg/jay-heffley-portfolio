# Code Auditor

**Status:** Published interface

A developer-facing interface for inspecting source code and reviewing diagnostic findings.

## Where to start
1. Open the published project or watch the recording.
2. Look at the analysis controls and report layout.
3. Use only fictional or public source if you choose to try the live interface.

## Why I built it

I kept hearing that AI-generated code needed a serious review before anyone used it. I wanted the same standard for my own handwritten code, AI-assisted code and code someone asked me to help debug. I built Code Auditor to get a readable set of findings I could investigate, not a green light to ship.

## What I built

A web prototype around code inspection and defensive review. The public project opens a structured analysis interface.

## A decision I made

Keep the analysis UI separate from the individual source projects. Treat results as leads for a human reviewer, not proof that an application is secure.

## What I can show

The public interface and its front-end assets loaded. This portfolio does not claim a successful live scan or unlock.

## Known limits

Some actions can be gated. Paid or backend processing was not verified. Do not paste secrets or private client source into a public demo.

## What went wrong and what changed

### The preview made unchanged code look as if it had been repaired

- What I changed: I only show the submitted preview after a repair, and show which findings remain instead of implying a perfect result.
- How I checked: Regression cases confirm there is no pre-repair preview and unchanged code is reported as zero automatic changes.

### A working page did not prove that processing was healthy

- What I changed: I checked the public interface separately from the recorded diagnostic workflow. I used a shorter, defensive excerpt that sticks to review and does not show checkout or test source.
- How I checked: The page and its front-end assets loaded. The recording shows the historical workflow, not a new claim that current paid or gated operations work.

## What I’m still solving

Verify the current release end to end using harmless sample code, compare reported results against known examples, and document false positives plainly.

**Skills:** Separating interface health from feature verification · defensive review

## Tools and topics

Web interface, Defensive code review, Render

## Interview discussion

How would you present findings so people know what to verify first?

## Links

- [Open the Code Auditor interface](https://clean-code-t6w2.onrender.com/)
- [Prerecorded demonstration](../media/code-auditor.mp4)
