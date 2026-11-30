# GC Room Evaluator

**Status:** iOS source prototype

An experiment in scanning a room and carrying the measurements into the estimator without retyping them.

## Where to start
1. Watch the room options at the end of the estimator walkthrough for the current web workflow.
2. The native prototype needs Xcode and a compatible device for real scanning tests.

## The problem

The browser workflow can import a compatible scan file, but it cannot call Apple’s native room scanner directly.

## What I built

A native iOS source prototype designed to open Apple RoomPlan on compatible hardware and hand measurements into the estimate.

## A decision I made

Keep the existing manual and photo paths. A phone without LiDAR can still do the job another way.

## What I can show

The native source and prototype instructions exist. The public estimator’s current room import is shown in its walkthrough.

## Known limits

No tested on-device native build, App Store release, or public installer is claimed. The web import and a native in-app scan are different things.

## What went wrong and what changed

### The browser cannot open Apple’s native room scanner

- What I changed: I separated the native RoomPlan experiment from the browser estimator. The prototype is designed to hand measurements back into the existing review screen instead of retyping them.
- How I checked: The web route has a compatible-file import. The native source exists; an on-device scan or distribution is not verified.

## What I’m still solving

Run the native build on LiDAR hardware, compare rectangular and irregular rooms against physical measurements, and check cancel, permission denial, and backup handoff.

**Skills:** Platform limitations · fallback design · hardware test planning

## Tools and topics

Swift, Apple RoomPlan, Native-to-web handoff

## Interview discussion

How do you add optional hardware features without breaking the ordinary workflow?

## Links

- [See room options in GC Field Estimator](gc-field-estimator.html#demo)
