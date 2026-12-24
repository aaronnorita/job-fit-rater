# Job Fit Rater

This repo has two parts: a **rater** that scores one job description, and a **[job scout](scout/README.md)** template, a scheduled agent that finds roles, scores them with the rater and drafts outreach for review.

## The rater

A personal framework, packaged as a Claude Code skill, that scores a job description 0-100 on **Fit**, **Earning Potential**, **Work-Life Balance** and **Prestige**, then returns a composite, a verdict, a Reach flag and a separate odds read.

I built this by directing Claude Code: I defined the framework, the weights and the failure modes I wanted guarded against, and iterated on it against real job postings. The skill has been revised many times as I caught it taking shortcuts (for example, replacing the weighted calculation with a gut-feel impression).

## How it works

- `skill/SKILL.md` is the rules engine: weights, Fit sub-factors, verdict tiers, Reach flag, odds read.
- `job_context.example.md` is the template for the personal data the skill reads (comp floor, locations, role priorities, accuracy rules). Your filled-in `job_context.md` is gitignored.
- `skill/scoring.py` does the arithmetic deterministically. The model judges the sub-scores, then the skill has it run the script, which applies the weights and thresholds so they are identical every run.
- `tests/` checks the weights, the 80+ conditional shift, verdict boundaries and Reach logic.
- `examples/worked_example.md` walks through a fictional posting end to end.

## Design choices worth noting

- **Score and odds are separate.** The composite says how good the role is for you. Odds say how likely you are to get it. Mixing them hides both.
- **Reach never inflates the score.** It is a separate callout for roles worth applying to despite the number, and it needs a closeable gap (50-74), not a genuine mismatch.
- **Conditional weights.** When Fit is already 80+, weight shifts from Prestige toward pay and sustainability.
- **Sub-scores before the composite.** Each Fit sub-factor is scored independently to avoid a single holistic impression driving the result.
- **Context file is data, skill is rules.** Personal constraints live outside the skill so the framework stays shareable.

## Use it

```bash
cp job_context.example.md job_context.md   # fill in your details
mkdir -p ~/.claude/skills/job-fit-rater && cp skill/SKILL.md skill/scoring.py ~/.claude/skills/job-fit-rater/
```

Then paste a job description into Claude Code from the folder containing your `job_context.md`.

## Test

```bash
python3 -m unittest discover tests
```

## License

MIT
