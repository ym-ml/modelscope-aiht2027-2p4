import math

import pytest

from aiht2027.rewards import analyze_group


def test_constant_reward_shifts_totals_but_cancels_in_advantages():
    rewards = {"visual": [1, 2, 3], "functional": [1, 1, 1]}
    group = analyze_group(rewards, {"visual": 1, "functional": 100})
    assert group.totals == [101, 102, 103]
    assert group.advantages == pytest.approx([-1, 0, 1], abs=1e-6)
    assert group.components["functional"].weighted_std == 0
    assert group.components["functional"].mean_abs_delta == pytest.approx(0)


def test_mixed_rewards_can_reverse_all_four_signs():
    rewards = {"visual": [4.8, 4.5, 4.2, 3.9], "functional": [0, 0, 1, 1]}
    low = analyze_group(rewards, {"visual": 1, "functional": 0.1})
    high = analyze_group(rewards, {"visual": 1, "functional": 10})
    assert [a > 0 for a in low.advantages] == [True, True, False, False]
    assert [a > 0 for a in high.advantages] == [False, False, True, True]
    assert high.components["functional"].mean == 0.5
    assert high.components["functional"].weighted_std == pytest.approx(10 / math.sqrt(3))
    assert low.components["functional"].flip_rate == 0
    assert high.components["functional"].flip_rate == 1


def test_opposing_components_can_cancel_without_flipping_signs():
    group = analyze_group({"x": [0, 1], "y": [1, 0]}, {"x": 1, "y": 1})
    assert group.advantages == [0, 0]
    assert group.components["x"].mean_abs_delta == pytest.approx(1 / math.sqrt(2), abs=1e-6)
    assert group.components["x"].flip_rate == 0


def test_single_component_has_zero_baseline_when_removed():
    group = analyze_group({"score": [0, 1]}, {"score": 1})
    assert group.components["score"].mean_abs_delta == pytest.approx(1 / math.sqrt(2), abs=1e-6)
    assert group.components["score"].flip_rate == 0


@pytest.mark.parametrize(
    ("rewards", "weights"),
    [
        ({}, {}),
        ({"x": [1]}, {"x": 1}),
        ({"x": [1, 2]}, {"y": 1}),
        ({"x": [1, 2], "y": [1, 2, 3]}, {"x": 1, "y": 1}),
        ({"x": [1, math.nan]}, {"x": 1}),
        ({"x": [1, 2]}, {"x": math.inf}),
    ],
)
def test_invalid_group_is_rejected(rewards, weights):
    with pytest.raises(ValueError):
        analyze_group(rewards, weights)
