"""Weather plugin — fetches and displays weather data with alerts and AQI."""

import io
import sys

from plugins.interface import TodayPlugin, PluginContext
from core.weather.fetcher import WeatherFetcher


class WeatherPlugin(TodayPlugin):
    name = "weather"
    section = "weather"
    priority = 40

    def __init__(self, config=None):
        super().__init__(config)
        self._fetcher = None

    def on_load(self, ctx: PluginContext):
        self._fetcher = WeatherFetcher(ctx.config)

    def render(self, ctx: PluginContext) -> str:
        buf = io.StringIO()
        old_stdout = sys.stdout
        sys.stdout = buf
        try:
            self._fetcher.show(city=getattr(ctx.args, 'city', None))
        finally:
            sys.stdout = old_stdout
        return buf.getvalue().rstrip()


plugin = WeatherPlugin()
