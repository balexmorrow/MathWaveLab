"""Lightweight wave generator tracking a pseudo-vessel motion."""
from dataclasses import dataclass, field
import math
import random
from typing import List


@dataclass
class WaveSample:
    """Data point representing the height at a given time."""
    time: float
    height: float


@dataclass
class WaveGenerator:
    length_seconds: float = 60.0
    sample_rate: int = 10
    base_amplitude: float = 1.0
    base_period: float = 8.0
    seed: int = field(default_factory=lambda: random.randint(0, 9999))

    def generate_series(self) -> List[WaveSample]:
        """Return sampled height points for a single pass."""
        random.seed(self.seed)
        total_points = int(self.length_seconds * self.sample_rate)
        series: List[WaveSample] = []
        for index in range(total_points):
            phase = index / self.sample_rate / self.base_period
            swell = math.sin(phase * 2 * math.pi)
            noise = random.uniform(-0.2, 0.2)
            height = (self.base_amplitude + noise) * swell
            timestamp = index / self.sample_rate
            series.append(WaveSample(time=round(timestamp, 3), height=round(height, 4)))
        return series

    def describe_run(self) -> str:
        """Give a quick description that can be logged."""
        return (
            f\"AuralTide run with {self.length_seconds}s at {self.sample_rate}Hz, "
            f\"amplitude {self.base_amplitude}, period ~{self.base_period}s, seed {self.seed}.\"
        )
