# Local File Organizer

## Start here

Read the four disposable-file checks. No personal folder or file listing is needed. [View the project page](file-organizer.html).

**Status:** Local utility

Review proposed changes before organizing files on a working Mac.


## Why I built it

I built this because my own Mac files get messy. I needed a way to see what would move, where it would go and what I should leave alone before doing anything to the real folders.

## What I built

A local Python workspace with a review area, staging, state, and reports for file-organization work.

## A decision I made

Keep the proposed changes and the review separate from the actual files. Work on a copy when demonstrating.

## What I can show

The local utility and its review and staging workspace exist. A public run that changes files is deliberately not offered.

## Known limits

No personal filenames, filesystem inventory or automatic deletion workflow is included.

## What went wrong and what changed

### A cleanup was too risky if “similar” meant “safe to move”

- What I changed: I kept the staging area and proposed changes separate from the originals. I only show the workflow using disposable examples.
- How I checked: In the Mac Organizer prototype, sample-file tests recorded a move, a copy, a blocked delete, and a blocked overwrite. These tests used disposable files, not my Downloads folder.

## What I’m still solving

Test similarly named files with different contents and verify recovery from a suggested move. I have not measured model classification accuracy.

**Skills:** Risk assessment · reversible automation · test fixtures

## Tools and topics

Python, Local filesystem, Review workflow
