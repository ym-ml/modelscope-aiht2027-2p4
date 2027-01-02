"""Inspect scalar GRPO rewards for candidates sampled from a single prompt."""

from dataclasses import dataclass
from math import fsum, isfinite
from statistics import mean, stdev


@dataclass
class ComponentStats:
    mean: float
    weighted_std: float
    mean_abs_delta: float
    flip_rate: float


@dataclass
class GroupAnalysis:
    totals: list[float]
    advantages: list[float]
    components: dict[str, ComponentStats]


def _normalize(scores: list[float]) -> list[float]:
    """Use the sample standard deviation and epsilon from verl's outcome GRPO."""
    center = mean(scores)
    scale = stdev(scores) + 1e-6
    # Avoid counting floating-point noise at a tie as a sign flip.
    return [0.0 if abs(x - center) < 1e-12 else (x - center) / scale for x in scores]


def analyze_group(rewards: dict[str, list[float]], weights: dict[str, float]) -> GroupAnalysis:
    """Each column has the same candidate order. Remove one column at a time and renormalize."""
    if not rewards or rewards.keys() != weights.keys():
        raise ValueError("Provide one weight per reward component")
    size = len(next(iter(rewards.values())))
    if size < 2 or any(len(column) != size for column in rewards.values()):
        raise ValueError("Each component must score the same group of at least two candidates")

    weighted = {name: [weights[name] * x for x in column] for name, column in rewards.items()}
    if any(not isfinite(x) for column in weighted.values() for x in column):
        raise ValueError("Weighted rewards must be finite")

    def totals_without(exclude: str | None = None) -> list[float]:
        return [
            fsum(column[i] for name, column in weighted.items() if name != exclude)
            for i in range(size)
        ]

    totals = totals_without()
    advantages = _normalize(totals)
    components = {}
    for name, column in rewards.items():
        without = _normalize(totals_without(name))
        pairs = list(zip(advantages, without, strict=True))
        components[name] = ComponentStats(
            mean=mean(column),
            weighted_std=stdev(weighted[name]),
            mean_abs_delta=mean(abs(a - b) for a, b in pairs),
            flip_rate=sum(a * b < 0 for a, b in pairs) / size,
        )
    return GroupAnalysis(totals, advantages, components)
