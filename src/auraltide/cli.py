"""Simple CLI to sample the latest AuralTide wave generator."""
import argparse
import json
from pathlib import Path
from typing import Dict

from .analysis import summarize_wave
from .generator import WaveGenerator
from .report import build_report, save_report


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="auraltide",
        description="Sample fake ocean waves and print a summary.",
    )
    parser.add_argument("--duration", type=float, default=90.0, help="Seconds to simulate.")
    parser.add_argument("--rate", type=int, default=12, help="Samples per second.")
    parser.add_argument("--seed", type=int, help="Optional seed to reproduce the run.")
    parser.add_argument(
        "--format",
        choices=["json", "summary"],
        default="summary",
        help="Output either quick summary text or JSON data.",
    )
    parser.add_argument("--output", type=Path, help="Write the report JSON to this path.")
    return parser


def format_summary(stats: Dict[str, float]) -> str:
    return (
        " | ".join(
            [
                f"count={stats['count']}",
                f"mean={stats['mean']:.3f}",
                f"peak={stats['peak']:.3f}",
                f"trough={stats['trough']:.3f}",
            ]
        )
    )


def run_cli() -> None:
    parser = build_parser()
    args = parser.parse_args()
    generator = WaveGenerator(
        length_seconds=args.duration,
        sample_rate=args.rate,
        seed=args.seed if args.seed is not None else random_seed(),
    )
    samples = generator.generate_series()
    summary = summarize_wave(samples)
    report = build_report(generator.describe_run(), summary)
    if args.output:
        saved = save_report(args.output, report)
        print(f"Wrote report to {saved}")
    if args.format == "json":
        print(json.dumps(report))
    else:
        print(generator.describe_run())
        print(format_summary(summary))


def random_seed() -> int:
    import random

    return random.randint(0, 9999)


if __name__ == "__main__":
    run_cli()
