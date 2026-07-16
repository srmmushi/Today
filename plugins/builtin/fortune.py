"""Fortune plugin — daily fortune, zodiac signs, and advice."""

import io
import sys

from plugins.interface import TodayPlugin, PluginContext
from core.fortune.calculator import FortuneCalculator


class FortunePlugin(TodayPlugin):
    name = "fortune"
    section = "fortune"
    priority = 30

    def __init__(self, config=None):
        super().__init__(config)
        self._calc = None

    def on_load(self, ctx: PluginContext):
        self._calc = FortuneCalculator(ctx.config)

    def render(self, ctx: PluginContext) -> str:
        buf = io.StringIO()
        old_stdout = sys.stdout
        sys.stdout = buf
        try:
            self._calc.display(algorithm=getattr(ctx.args, 'algorithm', None))
        finally:
            sys.stdout = old_stdout
        return buf.getvalue().rstrip()


plugin = FortunePlugin()
