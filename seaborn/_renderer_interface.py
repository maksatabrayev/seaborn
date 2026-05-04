"""Abstract renderer interfaces — each interface is narrow and role-specific."""
from abc import ABC, abstractmethod


class BaseRenderer(ABC):
    """Core 2-D rendering contract shared by all renderers."""

    @abstractmethod
    def render_line(self, x, y, **kwargs): ...

    @abstractmethod
    def render_scatter(self, x, y, **kwargs): ...

    @abstractmethod
    def set_xlabel(self, label): ...

    @abstractmethod
    def set_ylabel(self, label): ...


class ThreeDRenderer(ABC):
    """Additional contract for renderers that support 3-D projection."""

    @abstractmethod
    def render_surface(self, x, y, z, **kwargs): ...

    @abstractmethod
    def set_z_label(self, label): ...

    @abstractmethod
    def set_view_angle(self, elev, azim): ...


class AnimatedRenderer(ABC):
    """Additional contract for renderers that support animation."""

    @abstractmethod
    def start_animation(self, interval_ms): ...

    @abstractmethod
    def stop_animation(self): ...

    @abstractmethod
    def export_animation(self, path): ...


class MatplotlibRenderer(BaseRenderer):
    """2-D Matplotlib renderer — only implements what it actually supports."""

    def render_line(self, x, y, **kwargs):
        pass  # real implementation omitted

    def render_scatter(self, x, y, **kwargs):
        pass

    def set_xlabel(self, label):
        pass

    def set_ylabel(self, label):
        pass


class Matplotlib3DRenderer(MatplotlibRenderer, ThreeDRenderer):
    """3-D Matplotlib renderer — extends 2-D renderer with depth capabilities."""

    def render_surface(self, x, y, z, **kwargs):
        pass

    def set_z_label(self, label):
        pass

    def set_view_angle(self, elev, azim):
        pass


class AnimatedMatplotlibRenderer(MatplotlibRenderer, AnimatedRenderer):
    """2-D renderer that additionally supports frame-by-frame animation."""

    def start_animation(self, interval_ms):
        pass

    def stop_animation(self):
        pass

    def export_animation(self, path):
        pass
