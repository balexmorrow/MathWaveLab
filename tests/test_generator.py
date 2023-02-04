from src.auraltide.generator import WaveGenerator
from src.auraltide.analysis import summarize_wave


def test_wave_generator_length():
    generator = WaveGenerator(length_seconds=5, sample_rate=3, seed=123)
    series = generator.generate_series()
    assert len(series) == 15


def test_summary_peak_trough():
    generator = WaveGenerator(length_seconds=3, sample_rate=2, seed=321, base_amplitude=0.5)
    series = generator.generate_series()
    summary = summarize_wave(series)
    assert summary["count"] == 6
    assert summary["peak"] >= summary["trough"]
