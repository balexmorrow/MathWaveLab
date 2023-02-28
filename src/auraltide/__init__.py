"""AuralTide root package for wave utilities."""
from .analysis import summarize_wave
from .cli import run_cli
from .generator import WaveGenerator
from .report import build_report, save_report

__all__ = ["WaveGenerator", "summarize_wave", "run_cli", "build_report", "save_report"]
