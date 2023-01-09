"""Lightweight wave generator tracking pseudo-vessel motion."""
from dataclasses import dataclass, field
from typing import List
import random
import math

@dataclass
class WaveGenerator:
    length_seconds: float = 60.0
    sample_rate: int = 10
    base_amplitude: float = 1.0
    base_period: float = 8.0
    seed: int = field(default_factory=lambda: random.randint(0, 9999))

    def generate_series(self) -> List[float]:
        """Return a list of height checkpoints for a single pass."""
        random.seed(self.seed)
        total_points = int(self.length_seconds * self.sample_rate)
        series = []
        for index in range(total_points):
            phase = index / self.sample_rate / self.base_period
            swell = math.sin(phase * 2 * math.pi)
            noise = random.uniform(-0.2, 0.2)
            height = (self.base_amplitude + noise) * swell
            series.append(round(height, 3))
        return series
