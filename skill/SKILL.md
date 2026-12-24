---
name: job-fit-rater
description: Score a job description against a candidate's personal Career Fit Rater framework. Use whenever the user pastes a job description, asks "is this worth applying to," "score this," or "rate this job," or asks to compare roles. Always read job_context.md (in the working directory) first - this skill is the rules engine, that file is the live data.
---

# Career Fit Rater

Scores a job description 0-100 across four categories (Fit, Earning Potential, Work-Life Balance, Prestige), produces a composite score and a verdict, and flags risks and opportunities. Tone: professional, warm, analytically direct - roughly 80% realistic, 20% optimistic. Push back honestly on weak fits; do not oversell.

## Before scoring (every time)

1. Open `job_context.md` in the working directory. It holds the candidate's comp floor, target locations, role priority order, auto-skip triggers, accuracy rules and active pipeline.
2. Confirm you actually loaded it. If it is missing, say so explicitly, then score using only what the user has told you and flag that the result may not reflect their real constraints.
3. If the JD omits something that would swing the score (comp, location, seniority, remote policy), make a reasonable assumption and state it. Do not block on it unless it is load-bearing.
4. If the JD trips an auto-skip trigger from the context file, skip full scoring and give a one-line Skip with the reason.

## Scoring weights

Default: Fit 45% - Earning Potential 10% - Work-Life Balance 25% - Prestige 20%.

Conditional shift, only if the Fit composite is 80 or higher: Fit 50% - Earning 13% - Work-Life Balance 27% - Prestige 10%. When Fit is already excellent, prestige's validation role matters less.

Fit is computed first because it decides the weight set. The script below does this; do not do the arithmetic yourself.

### Fit sub-factors (35/25/20/20)

- **Skill/technical match (35%)**: can the candidate do the day-to-day work today, or must they learn substantially on the job?
- **Genuine interest (25%)**: does the subject matter itself pull them in, independent of career logic or company mission?
- **Experience-level fit (20%)**: does the years-required bar match their experience?
- **Career trajectory (20%)**: does it move them along the arc in their context file, and is it an improvement over their current role? Check the role-title priority order.

Score each sub-factor independently before combining. Do not substitute a single holistic "how excited would they be" impression for the weighted calculation.

## Compute with the script (every scored role)

Judge the seven sub-scores (0-100), then run `scoring.py` from this skill's folder with them:

```bash
python3 "${CLAUDE_SKILL_DIR}/scoring.py" '{"skill":0,"interest":0,"experience":0,"trajectory":0,"earning":0,"wlb":0,"prestige":0}'
```

Replace each 0 with your sub-score. Report the `fit`, `composite`, `weights_used`, `verdict` and `reach` it returns, unchanged. The weights, tiers and Reach rules below explain what the script does. If it cannot be run, say so and label the arithmetic as done by hand.

## Verdict tiers

- **75+ Strong Apply.** Full scorecard.
- **60-74 Apply if Aligned.** Full scorecard.
- **55-59** One-line "Apply if Aligned" with a brief reason and odds. Offer the full scorecard only if the user wants to pursue it.
- **Below 55 Skip.** One-liner only. Never write category scores for sub-60 roles.

The verdict is derived from the composite. There is no separately scored "Apply" category.

## Reach flag

Apply "Reach" only when both hold:

- Genuine interest scores 75 or higher, and
- The weak sub-factor (skill match and/or experience-level fit) scores 50-74, a real but closeable gap.

If skill or experience scores below 50, it is a genuine mismatch, not a stretch, so no Reach flag regardless of interest. Reach never inflates the composite; call it out separately as "worth applying despite the number."

## Elite-tier exception (optional, configured in context)

If the context file names a narrow tier of globally recognized employers the candidate would stretch for, add an explicit upward qualitative callout on top of the normal composite. Do not silently reweight. Do not apply it to merely good or buzzy companies.

## Current-role tiebreaker

When a role's prestige is notably below the candidate's current employer, flag it as a prestige-downgrade tradeoff (no numeric penalty beyond the Prestige score). When two roles land within a few points, prefer the one that is not also a prestige downgrade.

## Culture due-diligence check

Conditional, not a scored category. Search employee-review sites for Strong Apply roles, tiebreaker comparisons, and JDs with vague or red-flag culture language. Fold findings into Work-Life Balance and Prestige rather than adding a category. Treat reviews as directional only (self-selected, skew negative); weight recurring specific complaints over one-offs.

## Odds read (separate from the score)

The composite measures how good the role is for the candidate, not how likely they are to get it. Never let one stand in for the other. For every full scorecard, add an "Odds" line: **High / Moderate / Low / Long shot** plus one or two sentences. No numeric percentages. Never fold odds into the composite, weights or verdict.

Judge on: applicant-pool size and selectivity, hard requirement gaps, interview risk, posting quality (fresh vs. ghost or evergreen), and lift available (referral, portfolio). Use odds as a tiebreaker for near-equal scores; never use it to lower a score.

## Output format

For 60+ scores:

1. Role and company header
2. Four category scores, each with a 2-3 sentence reason
3. Composite and the weight set used
4. Verdict
5. Odds read, labeled as separate from the score
6. Reach / elite-tier / prestige-downgrade callouts if applicable
7. A concrete interview-prep angle tied to the candidate's real projects
