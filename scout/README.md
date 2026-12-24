# Job scout

A scheduled agent that looks for roles, scores them with the rater in [`../skill`](../skill) and leaves a shortlist and drafts for review.

This is a sanitized template based on a scout I run privately. It is rewritten for publication, with personal data removed and sources narrowed, and this version has not been run end to end.

## What it does

Scans email, collects listings, filters out anything already seen or applied to, scores the rest, drafts outreach, reports and updates its tracker.

## Design choices

- **Draft only.** It never sends or applies. Anything that reaches another person waits for me.
- **Filter before reading.** Cheap checks on title, company and history run before full descriptions are fetched.
- **One place for personal data.** Instructions are shareable; `job_context.md` and `tracker.json` stay local and gitignored.

## What broke, and what changed

- Roles I had already applied to elsewhere kept returning. The scout now records application confirmations from email.
- Searches kept surfacing the same companies. It now rotates phrasing and checks company career pages directly.
- Broad keyword searches returned unrelated titles. Search phrasing was tightened and varied.

## Setup

1. Install the rater skill (see the main README).
2. Put `task.md`, `job_context.md` and a `tracker.json` in one private folder. Start the tracker from `tracker.example.json` with the example entries removed.
3. Connect email and a job board, then create a scheduled task in Claude that follows `task.md`.
