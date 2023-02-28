"""Helpers to assemble small experiment reports."""
from pathlib import Path
import json
from typing import Dict


def build_report(description: str, stats: Dict[str, float]) -> Dict[str, object]:
    return {"description": description, "stats": stats}


def save_report(target: Path, report: Dict[str, object]) -> Path:
    formatted = json.dumps(report, indent=2)
    target.write_text(formatted)
    return target
