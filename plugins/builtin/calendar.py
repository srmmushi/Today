"""Calendar plugin — monthly grid with lunar date, time, and region."""

from datetime import date

from plugins.interface import TodayPlugin, PluginContext
from core.calendar.generator import CalendarGenerator
from core.time.fetcher import TimeFetcher


class CalendarPlugin(TodayPlugin):
    name = "calendar"
    section = "calendar"
    priority = 20

    def __init__(self, config=None):
        super().__init__(config)
        self._gen = None

    def on_load(self, ctx: PluginContext):
        self._gen = CalendarGenerator(ctx.config)

    def render(self, ctx: PluginContext) -> str:
        year = getattr(ctx.args, 'year', None) or date.today().year
        month = getattr(ctx.args, 'month', None) or date.today().month
        formatter = self._gen.formatter
        weeks = self._gen.generate_weeks(year, month, formatter.week_start)
        time_data = TimeFetcher(self.config).fetch()
        parts = []
        grid = formatter.format_calendar_grid(year, month, weeks, time_data=time_data)
        if grid:
            parts.append(grid)
        show_lunar = not getattr(ctx.args, 'no_lunar', False) if getattr(ctx.args, 'no_lunar', None) is not None else formatter.show_lunar
        if show_lunar:
            today = date.today()
            lunar = formatter.format_lunar_info(today.year, today.month, today.day)
            if lunar:
                parts.append(lunar)
        return "\n".join(parts)


plugin = CalendarPlugin()
