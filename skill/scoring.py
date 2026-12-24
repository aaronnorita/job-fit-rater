"""Deterministic core of the Career Fit Rater.

The LLM judges the 0-100 sub-scores from a job description. This module does
the arithmetic so the weights, conditional shift, verdict tiers and Reach flag
are applied identically every time.
"""

from dataclasses import dataclass

FIT_WEIGHTS = {"skill": 0.35, "interest": 0.25, "experience": 0.20, "trajectory": 0.20}

DEFAULT_WEIGHTS = {"fit": 0.45, "earning": 0.10, "wlb": 0.25, "prestige": 0.20}
HIGH_FIT_WEIGHTS = {"fit": 0.50, "earning": 0.13, "wlb": 0.27, "prestige": 0.10}
HIGH_FIT_THRESHOLD = 80


@dataclass(frozen=True)
class Result:
    fit: float
    composite: float
    weights_used: str
    verdict: str
    reach: bool


def fit_score(skill, interest, experience, trajectory):
    scores = {"skill": skill, "interest": interest,
              "experience": experience, "trajectory": trajectory}
    return sum(FIT_WEIGHTS[k] * v for k, v in scores.items())


def verdict(composite):
    if composite >= 75:
        return "Strong Apply"
    if composite >= 60:
        return "Apply if Aligned"
    if composite >= 55:
        return "Apply if Aligned (one-liner)"
    return "Skip"


def reach_flag(interest, skill, experience):
    """Reach: interest 75+ and the weakest of skill/experience in 50-74."""
    weakest = min(skill, experience)
    return interest >= 75 and 50 <= weakest <= 74


def score(skill, interest, experience, trajectory, earning, wlb, prestige):
    fit = fit_score(skill, interest, experience, trajectory)
    high = fit >= HIGH_FIT_THRESHOLD
    w = HIGH_FIT_WEIGHTS if high else DEFAULT_WEIGHTS
    composite = (w["fit"] * fit + w["earning"] * earning
                 + w["wlb"] * wlb + w["prestige"] * prestige)
    composite = round(composite, 1)
    return Result(
        fit=round(fit, 2),
        composite=composite,
        weights_used="high-fit" if high else "default",
        verdict=verdict(composite),
        reach=reach_flag(interest, skill, experience),
    )


if __name__ == "__main__":
    import json
    import sys

    args = json.loads(sys.argv[1])
    print(score(**args))
