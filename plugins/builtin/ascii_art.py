"""ASCII art plugin — renders figlet banners with gradients and effects."""

from plugins.interface import TodayPlugin, PluginContext
from core.ascii.renderer import AsciiRenderer


class AsciiArtPlugin(TodayPlugin):
    name = "ascii_art"
    section = "ascii"
    priority = 10

    def __init__(self, config=None):
        super().__init__(config)
        self._renderer = None

    def on_load(self, ctx: PluginContext):
        self._renderer = AsciiRenderer(ctx.config)

    def render(self, ctx: PluginContext) -> str:
        text = getattr(ctx.args, 'ascii_text', None) or ctx.config.get("ascii_art", {}).get("text", "Today")
        font = ctx.config.get("display", {}).get("ascii_font", "tarty1")
        raw = self._renderer.render_text(text=text, font=font)
        if not raw:
            return ""
        if self._renderer.gradient_enabled:
            mode = getattr(ctx.args, 'gradient_mode', None) or self._renderer.gradient_mode
            return self._renderer.gradient.apply_gradient_to_lines(raw, mode=mode)
        return raw


plugin = AsciiArtPlugin()
