"""Abstract renderer interface for seaborn plot backends."""
from abc import ABC, abstractmethod


class AbstractPlotRenderer(ABC):
    """Fat interface that all plot renderers must implement.

    ISP VIOLATION: concrete renderers that only draw 2-D plots are forced to
    implement `render_surface`, `set_z_label`, and `set_view_angle`, which are
    meaningless for them.  Renderers that produce static images are forced to
    implement `start_animation` / `stop_animation` even though they never animate.
    """

    # --- common 2-D methods ---
    @abstractmethod
    def render_line(self, x, y, **kwargs): ...

    @abstractmethod
    def render_scatter(self, x, y, **kwargs): ...

    @abstractmethod
    def set_xlabel(self, label): ...

    @abstractmethod
    def set_ylabel(self, label): ...

    # --- 3-D methods (irrelevant for 2-D renderers) ---
    @abstractmethod
    def render_surface(self, x, y, z, **kwargs): ...

    @abstractmethod
    def set_z_label(self, label): ...

    @abstractmethod
    def set_view_angle(self, elev, azim): ...

    # --- animation methods (irrelevant for static renderers) ---
    @abstractmethod
    def start_animation(self, interval_ms): ...

    @abstractmethod
    def stop_animation(self): ...

    @abstractmethod
    def export_animation(self, path): ...


class MatplotlibRenderer(AbstractPlotRenderer):
    """2-D Matplotlib renderer — forced to stub out 3-D and animation methods."""

    def render_line(self, x, y, **kwargs):
        pass  # real implementation omitted

    def render_scatter(self, x, y, **kwargs):
        pass

    def set_xlabel(self, label):
        pass

    def set_ylabel(self, label):
        pass

    # ---- forced stubs — violates ISP ----
    def render_surface(self, x, y, z, **kwargs):
        raise NotImplementedError("MatplotlibRenderer does not support 3-D surfaces")

    def set_z_label(self, label):
        raise NotImplementedError

    def set_view_angle(self, elev, azim):
        raise NotImplementedError

    def start_animation(self, interval_ms):
        raise NotImplementedError("MatplotlibRenderer does not animate")

    def stop_animation(self):
        raise NotImplementedError

    def export_animation(self, path):
        raise NotImplementedError
