"""Change the functional weight while holding the four synthetic candidates fixed."""

import argparse

from aiht2027.rewards import analyze_group


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gamma", type=float, nargs="+", default=[0.1, 10.0])
    args = parser.parse_args()

    for functional in ([1, 1, 1, 1], [0, 0, 1, 1]):
        rewards = {"visual": [4.8, 4.5, 4.2, 3.9], "functional": functional, "format": [1] * 4}
        print(f"\nFunctional = {functional}   |   candidates A, B, C, D")
        for gamma in args.gamma:
            weights = {"visual": 1.0, "functional": gamma, "format": 0.1}
            group = analyze_group(rewards, weights)
            scores = ", ".join(f"{x:.2f}" for x in group.totals)
            advantages = ", ".join(f"{a:+.3f}" for a in group.advantages)
            print(f"γ={gamma:g}   R=[{scores}]   A=[{advantages}]")
            print("  component       mean   weighted_std    mean|ΔA|    flips")
            for name, stats in group.components.items():
                print(
                    f"  {name:<12} {stats.mean:7.3f} {stats.weighted_std:14.3f}"
                    f" {stats.mean_abs_delta:11.3f} {stats.flip_rate:8.1%}"
                )


if __name__ == "__main__":
    main()
