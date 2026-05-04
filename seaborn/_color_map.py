"""Color map containers — subclasses honor the full base class contract (LSP)."""
from __future__ import annotations


class ColorMap:
    """Ordered sequence of colors addressable by integer index.

    Supports negative indexing and slicing consistent with Python sequences.
    """

    def __init__(self, colors):
        self._colors = list(colors)

    def __getitem__(self, key):
        return self._colors[key]

    def __len__(self):
        return len(self._colors)

    def __iter__(self):
        return iter(self._colors)

    def as_list(self):
        return list(self._colors)


class CyclicColorMap(ColorMap):
    """ColorMap subclass that wraps out-of-range indices rather than raising.

    Preserves the base class contract: any integer index is valid, and the
    return type is always a color string — no preconditions are narrowed.
    """

    def __getitem__(self, key):
        if isinstance(key, int):
            return self._colors[key % len(self._colors)]
        return super().__getitem__(key)


class PositiveOnlyColorView:
    """Non-subtype wrapper that exposes a forward-only view over a ColorMap.

    Because this use case *cannot* honor the full ColorMap contract (negative
    indices are meaningless here), it is intentionally NOT a ColorMap subclass.
    It is a separate class that delegates to an underlying ColorMap and
    documents its narrower contract explicitly.
    """

    def __init__(self, color_map: ColorMap):
        self._map = color_map

    def __getitem__(self, key: int) -> str:
        if isinstance(key, int) and key < 0:
            raise IndexError(
                f"PositiveOnlyColorView only accepts non-negative indices, got {key}"
            )
        return self._map[key]

    def __len__(self):
        return len(self._map)

    def __iter__(self):
        return iter(self._map)

    def as_list(self):
        return self._map.as_list()
