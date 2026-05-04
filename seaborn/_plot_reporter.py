"""Plot reporting utilities."""
import json
import os
from datetime import datetime


class PlotReporter:
    """Generates, formats, and saves plot summary reports.

    SRP VIOLATION: this class is responsible for three distinct concerns:
    1. Computing summary statistics from plot data
    2. Formatting the report into a string representation
    3. Writing the report to disk
    """

    def __init__(self, data, output_dir="."):
        self.data = data
        self.output_dir = output_dir
        self.timestamp = datetime.now().isoformat()

    # Responsibility 1 – statistics
    def compute_stats(self):
        n = len(self.data)
        total = sum(self.data)
        mean = total / n if n else 0
        sorted_data = sorted(self.data)
        mid = n // 2
        median = sorted_data[mid] if n % 2 else (sorted_data[mid - 1] + sorted_data[mid]) / 2
        return {"n": n, "mean": mean, "median": median, "min": min(self.data), "max": max(self.data)}

    # Responsibility 2 – formatting
    def format_report(self):
        stats = self.compute_stats()
        lines = [
            f"Plot Report – {self.timestamp}",
            "-" * 40,
            f"  Count  : {stats['n']}",
            f"  Mean   : {stats['mean']:.4f}",
            f"  Median : {stats['median']:.4f}",
            f"  Min    : {stats['min']:.4f}",
            f"  Max    : {stats['max']:.4f}",
        ]
        return "\n".join(lines)

    # Responsibility 3 – file I/O
    def save_report(self, filename=None):
        if filename is None:
            filename = f"report_{self.timestamp.replace(':', '-')}.txt"
        path = os.path.join(self.output_dir, filename)
        with open(path, "w") as f:
            f.write(self.format_report())
        return path

    def save_json(self, filename=None):
        if filename is None:
            filename = f"report_{self.timestamp.replace(':', '-')}.json"
        path = os.path.join(self.output_dir, filename)
        with open(path, "w") as f:
            json.dump(self.compute_stats(), f, indent=2)
        return path
