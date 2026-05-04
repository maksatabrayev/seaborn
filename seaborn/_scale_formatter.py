"""Axis scale formatting utilities — open for extension, closed for modification."""
from __future__ import annotations

from abc import ABC, abstractmethod


class BaseScaleFormatter(ABC):
    """Contract every scale formatter must satisfy."""

    @abstractmethod
    def format_tick(self, value: float) -> str: ...

    def format_axis(self, values):
        return [self.format_tick(v) for v in values]


class LinearFormatter(BaseScaleFormatter):
    def format_tick(self, value):
        return f"{value:.2f}"


class LogFormatter(BaseScaleFormatter):
    def format_tick(self, value):
        return f"10^{value:.1f}"


class SymlogFormatter(BaseScaleFormatter):
    def format_tick(self, value):
        sign = "+" if value >= 0 else "-"
        return f"{sign}{abs(value):.2f}"


class LogitFormatter(BaseScaleFormatter):
    def format_tick(self, value):
        return f"{value:.3f}"


class PercentFormatter(BaseScaleFormatter):
    def format_tick(self, value):
        return f"{value * 100:.1f}%"


_REGISTRY: dict[str, BaseScaleFormatter] = {
    "linear": LinearFormatter(),
    "log": LogFormatter(),
    "symlog": SymlogFormatter(),
    "logit": LogitFormatter(),
    "percent": PercentFormatter(),
}


def register_formatter(scale_type: str, formatter: BaseScaleFormatter) -> None:
    """Register a new scale formatter without modifying existing code."""
    _REGISTRY[scale_type] = formatter


class ScaleFormatter:
    """Delegates tick formatting to a registered strategy — no modification needed for new scales."""

    def format_tick(self, value: float, scale_type: str) -> str:
        try:
            return _REGISTRY[scale_type].format_tick(value)
        except KeyError:
            raise ValueError(f"Unknown scale type: {scale_type!r}")

    def format_axis(self, values, scale_type: str):
        try:
            return _REGISTRY[scale_type].format_axis(values)
        except KeyError:
            raise ValueError(f"Unknown scale type: {scale_type!r}")
