"""Plot reporting utilities — each class has one reason to change."""
import json
import os
from datetime import datetime


class PlotStatsCalculator:
    """Computes summary statistics from a list of numeric values."""

    def __init__(self, data):
        self.data = data

    def compute(self):
        n = len(self.data)
        if n == 0:
            return {"n": 0, "mean": None, "median": None, "min": None, "max": None}
        total = sum(self.data)
        mean = total / n
        sorted_data = sorted(self.data)
        mid = n // 2
        median = sorted_data[mid] if n % 2 else (sorted_data[mid - 1] + sorted_data[mid]) / 2
        return {"n": n, "mean": mean, "median": median, "min": min(self.data), "max": max(self.data)}


class PlotReportFormatter:
    """Formats a stats dict into a human-readable string."""

    def __init__(self, timestamp=None):
        self.timestamp = timestamp or datetime.now().isoformat()

    def format(self, stats):
        lines = [
            f"Plot Report – {self.timestamp}",
            "-" * 40,
            f"  Count  : {stats['n']}",
            f"  Mean   : {stats['mean']:.4f}" if stats["mean"] is not None else "  Mean   : N/A",
            f"  Median : {stats['median']:.4f}" if stats["median"] is not None else "  Median : N/A",
            f"  Min    : {stats['min']:.4f}" if stats["min"] is not None else "  Min    : N/A",
            f"  Max    : {stats['max']:.4f}" if stats["max"] is not None else "  Max    : N/A",
        ]
        return "\n".join(lines)


class PlotReportWriter:
    """Persists a formatted report or stats dict to disk."""

    def __init__(self, output_dir="."):
        self.output_dir = output_dir

    def write_text(self, content, filename):
        path = os.path.join(self.output_dir, filename)
        with open(path, "w") as f:
            f.write(content)
        return path

    def write_json(self, data, filename):
        path = os.path.join(self.output_dir, filename)
        with open(path, "w") as f:
            json.dump(data, f, indent=2)
        return path


class PlotReporter:
    """Thin façade that wires together the three single-responsibility classes."""

    def __init__(self, data, output_dir="."):
        ts = datetime.now().isoformat()
        self._calculator = PlotStatsCalculator(data)
        self._formatter = PlotReportFormatter(timestamp=ts)
        self._writer = PlotReportWriter(output_dir)
        self._ts = ts

    def save_report(self, filename=None):
        stats = self._calculator.compute()
        text = self._formatter.format(stats)
        filename = filename or f"report_{self._ts.replace(':', '-')}.txt"
        return self._writer.write_text(text, filename)

    def save_json(self, filename=None):
        stats = self._calculator.compute()
        filename = filename or f"report_{self._ts.replace(':', '-')}.json"
        return self._writer.write_json(stats, filename)
