# Worked example

Everything here is fictional: the company, the posting and the candidate.

## Fictional posting

**Northwind Analytics - Associate AI Workflow Engineer** (hybrid, Austin TX)

Build and maintain LLM-powered automations that replace manual reporting and reconciliation work for finance and operations teams. Python and SQL required; 1-3 years of experience; experience with prompt design or agent frameworks a plus. Series B, ~200 people. Salary $95-115K.

## Fictional candidate (from `job_context.example.md`)

2 years of experience in a finance operations role, strong Python and SQL, built a few personal automation projects with LLMs. Wants hands-on technical roles now, product strategy later. Soft comp floor of $85K. Target: Austin or remote.

## Sub-scores

| Fit sub-factor | Score | Reason |
|---|---|---|
| Skill/technical match (35%) | 75 | Python, SQL and LLM projects cover most of it; production agent frameworks are a gap. |
| Genuine interest (25%) | 80 | Automating finance workflows is exactly the work the candidate enjoys. |
| Experience-level fit (20%) | 70 | 2 years fits the range, but the team expects some prior production ownership. |
| Career trajectory (20%) | 75 | Priority-tier title and an improvement over the current role. |

**Fit = 0.35(75) + 0.25(80) + 0.20(70) + 0.20(75) = 75.25.** Below 80, so default weights apply.

| Category | Score |
|---|---|
| Fit | 75.25 |
| Earning potential | 70 |
| Work-life balance | 80 |
| Prestige | 60 |

**Composite = 0.45(75.25) + 0.10(70) + 0.25(80) + 0.20(60) = 72.9**

## Verdict: Apply if Aligned

**Reach flag: yes.** Interest is 80 (75+) and the weakest of skill and experience is 70 (in the 50-74 closeable range). Worth applying despite the number; the composite is not inflated.

**Odds (separate from the score): Moderate.** Mid-size company with a public posting, so the pool is real but not huge. The gap is production agent experience, which a public project or a referral could close.

**Interview-prep angle:** walk through one personal LLM automation end to end, covering how it failed and how it was evaluated.

Reproduce the arithmetic:

```bash
python3 skill/scoring.py '{"skill":75,"interest":80,"experience":70,"trajectory":75,"earning":70,"wlb":80,"prestige":60}'
```
