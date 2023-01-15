"""Helpers to describe what a wave run looks like."""
from typing import Iterable, List, Union


def summarize_wave(series: Iterable[Union[float, object]]) -> dict:
    """Turn a waveform into quick stats."""
    heights: List[float] = []
    for point in series:
        if hasattr(point, "height"):
            heights.append(point.height)
        elif isinstance(point, (int, float)):
            heights.append(point)
        else:
            continue

    if not heights:
        return {"count": 0, "mean": 0.0, "peak": 0.0, "trough": 0.0}

    mean = sum(heights) / len(heights)
    peak = max(heights)
    trough = min(heights)
    return {
        "count": len(heights),
        "mean": round(mean, 4),
        "peak": round(peak, 4),
        "trough": round(trough, 4),
    }
