"""Helpers to describe what a wave run looks like."""
from typing import List


def summarize_wave(series: List[float]) -> dict:
    """Turn a waveform into quick stats."""
    if not series:
        return {"count": 0, "mean": 0, "peak": 0}
    mean = sum(series) / len(series)
    peak = max(series)
    trough = min(series)
    return {
        "count": len(series),
        "mean": round(mean, 4),
        "peak": round(peak, 4),
        "trough": round(trough, 4),
    }
