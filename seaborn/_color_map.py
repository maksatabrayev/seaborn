"""Color map container with a restricted subclass that violates LSP."""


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


class PositiveOnlyColorMap(ColorMap):
    """LSP VIOLATION: narrows the precondition of __getitem__ by rejecting
    negative indices, which are valid in the base class contract.

    Any code that relies on `ColorMap` and receives a `PositiveOnlyColorMap`
    can break unexpectedly — a classic substitutability failure.
    """

    def __getitem__(self, key):
        if isinstance(key, int) and key < 0:
            raise IndexError(
                "PositiveOnlyColorMap does not support negative indexing"
            )
        if isinstance(key, slice):
            start, stop, step = key.indices(len(self._colors))
            if start < 0 or stop < 0:
                raise IndexError(
                    "PositiveOnlyColorMap does not support negative slice bounds"
                )
        return super().__getitem__(key)
