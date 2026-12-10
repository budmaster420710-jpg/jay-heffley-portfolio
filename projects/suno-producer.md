# Suno Producer

## Start here

Watch the archived build to see how song structure and production notes fit together. [View the project page](suno-producer.html).

**Status:** [Suno Producer 2 is live on Render](https://suno-producer-2.onrender.com/)

A music-writing workspace for developing a song idea into structured lyrics and a production prompt.


## Why I built it

I built Suno Producer because I kept struggling to get song sections, meta tags and atmosphere to carry the idea I had in my head. I wanted the lyrics, structure and production notes in one place so I could change one thing and hear what it did instead of rebuilding the whole prompt.

## What I built

An AI-assisted interface for shaping creative input, refining lyrics and assembling a prompt for the music workflow.

## A decision I made

Treat prompt drafting as its own useful step rather than promising that the interface can publish or generate the final song on a user’s behalf.

## What I can show

The earlier link now serves Hollowmouth House, not the Suno tool. It is deliberately not presented as a working demo.

## Known limits

Hosted music generation and direct Suno integration are not claimed.

## What went wrong and what changed

### The page deployed, but some browsers loaded an older script

- What I changed: I versioned the module links so the HTML and JavaScript ship together. I also gave the AI response a defined format after the interface and service disagreed.
- How I checked: The archived release records browser checks for switching modes without losing edits, and sample responses passed the expected format checks. That is historical verification, not a claim about the old URL today.

### The old live link no longer opened the music tool

- What I changed: I went back to an archived build, ran it on its own, and recorded one example with fictional material. I removed the old link from the live project list.
- How I checked: The archived app saved a sample locally and showed the lesson library. I did not test generation or use private music drafts.

## What I’m still solving

The AI-assisted recovery brought the prompt workspace back on its own Render site, separate from Hollowmouth. The hosted AI drafting backend and direct Suno integration remain outside this release.

**Skills:** Version recovery · isolated testing · honest release labels

## Tools and topics

JavaScript, Prompt workflows, Web interface


## Links

- [Recovery and verification walkthrough](suno-producer.html#recovery)
- [Archived local demonstration](../media/suno-producer.mp4)
