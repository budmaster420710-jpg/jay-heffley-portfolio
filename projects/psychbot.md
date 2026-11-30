# PsychBot

**Status:** Working local app

A desktop AI assistant built around conversation, playback, and guided meditation.

## Where to start
1. For a live interview, ask for a local demo with a fictional prompt.
2. Start with one response, then show voice and meditation controls without opening private sessions.

## The problem

I wanted a single desktop entry point instead of running separate commands to open the assistant and control voice playback.

## What I built

A Python desktop application with a Tkinter interface, an Ollama model, conversation and voice controls, and guided meditation with ambient sound options.

## A decision I made

Separate the desktop controls from model execution so the UI can be launched normally on the Mac. Do not describe the entire audio path as offline without testing that mode.

## What I can show

The original working build and its double-click Mac launcher were verified on the owner’s machine.

## Known limits

No public download or hosted demo is claimed. Local model and audio configuration are needed. This is not a medical or crisis tool.

## What went wrong and what changed

### The original app was awkward to reopen

- What I changed: I recovered the confirmed working build and set up a double-click Mac launcher so I did not need to start it through Python commands every time.
- How I checked: The executable and launcher are present. The restored build was confirmed before it was kept as the working copy.

### The first screen recording did not capture the app’s voice

- What I changed: I kept a clearly marked silent visual excerpt, cropped away the rest of the desktop, and hid the conversation.
- How I checked: The portfolio clip shows the original interface, but makes no claim about captured audio.

## What I’m still solving

Record the actual app audio on a clean sample session and verify whether each voice mode works without a network connection.

**Skills:** Local recovery · launcher packaging · isolating an audio capture problem

## Tools and topics

Python, Tkinter, Ollama, FFmpeg

## Interview discussion

How do you keep a desktop interface usable while a local model runs?

## Links

- [Prerecorded demonstration](../media/psychbot.mp4)
