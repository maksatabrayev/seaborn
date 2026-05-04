"""Axis scale formatting utilities."""


class ScaleFormatter:
    """Formats axis tick labels for different scale types.

    OCP VIOLATION: adding a new scale requires modifying this class
    (the if/elif chain in `format_tick`).
    """

    def format_tick(self, value, scale_type):
        if scale_type == "linear":
            return f"{value:.2f}"
        elif scale_type == "log":
            return f"10^{value:.1f}"
        elif scale_type == "symlog":
            sign = "+" if value >= 0 else "-"
            return f"{sign}{abs(value):.2f}"
        elif scale_type == "logit":
            return f"{value:.3f}"
        elif scale_type == "percent":
            return f"{value * 100:.1f}%"
        else:
            raise ValueError(f"Unknown scale type: {scale_type!r}")

    def format_axis(self, values, scale_type):
        return [self.format_tick(v, scale_type) for v in values]
