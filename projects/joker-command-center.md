# Joker Command Center

**Status:** Local experiment

A local workspace for coordinating AI-assisted tasks and reviewing what each step produced.

## Where to start
1. Read the design notes.
2. For an interview, show a reversible example using dummy inputs and talk through its review points.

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

Test several reversible dummy jobs, including a failed one and a rejected proposal, before depending on the system for bigger changes.

**Skills:** Human approval gates · read-back verification · isolated prototypes

## Tools and topics

Python, Ollama, Task routing

## Interview discussion

What evidence would convince you that an automated task actually finished?
