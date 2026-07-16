"""Calendar formatting and layout for terminal display."""

from datetime import datetime
from typing import List, Optional, Tuple

from colorama import Fore, Back, Style

from core.calendar.highlighter import DateHighlighter
from core.calendar.lunar import LunarCalendar
from utils.icons import IconManager
from utils.colors import colorize
from utils.i18n import t, get_i18n


MONTH_NAMES = [
    "", "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
]

WEEKDAY_SHORT = ["Mo", "Tu", "We", "Th", "Fr", "Sa", "Su"]
WEEKDAY_SHORT_SUNDAY = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]


class CalendarFormatter:
    """Formats calendar data into terminal-ready strings."""

    def __init__(self, config: Optional[dict] = None):
        self.config = config or {}
        display_config = self.config.get("today", {}).get("display", {})
        cal_config = self.config.get("today", {}).get("calendar", {})

        self.show_icons = display_config.get("show_icons", True)
        self.week_start = cal_config.get("week_start", "monday")
        self.show_lunar = display_config.get("show_lunar", True)
        self.highlighter = DateHighlighter(cal_config.get("highlight_today", True))
        self.lunar = LunarCalendar()
        self.icons = IconManager(self.show_icons)

    def format_month_header(self, year: int, month: int) -> str:
        month_name = t(MONTH_NAMES[month]) if MONTH_NAMES[month] else ""
        icon = self.icons.calendar_icon("calendar")
        return colorize(f"{icon}{month_name} {year}", "cyan", bold=True)

    def format_time_line(self, city: str = "", timezone: str = "") -> str:
        now = datetime.now()
        time_str = now.strftime("%H:%M:%S")
        parts = [f"\U0001f550 {time_str}"]
        if city:
            parts.append(f"{t('region')}: {city}")
        if timezone:
            parts.append(f"{t('timezone')}: {timezone}")
        return colorize(" | ".join(parts), "cyan")

    def format_weekday_headers(self) -> str:
        days = WEEKDAY_SHORT_SUNDAY if self.week_start == "sunday" else WEEKDAY_SHORT
        parts = []
        for i, day in enumerate(days):
            label = t(day)
            is_weekend = (i >= 5) if self.week_start == "monday" else (i >= 6 or i == 0)
            if is_weekend:
                parts.append(colorize(f"{label:>3}", "red"))
            else:
                parts.append(colorize(f"{label:>3}", "white", bold=True))
        return "".join(parts)

    def format_week(self, week_days: List[Tuple[int, int, int]]) -> str:
        parts = []
        for day_num, month_num, year_num in week_days:
            if day_num == 0:
                parts.append("   ")
            else:
                formatted = self.highlighter.format_day_number(day_num, year_num, month_num)
                parts.append(f" {formatted}")
        return "".join(parts)

    def format_lunar_info(self, year: int, month: int, day: int) -> Optional[str]:
        if not self.show_lunar:
            return None
        lunar_info = self.lunar.get_lunar_date(year, month, day)
        if lunar_info is None:
            return None
        icon = self.icons.calendar_icon("lunar")
        use_zh = get_i18n().lang == "zh"
        if use_zh:
            year_part = f"{lunar_info['year_name']}{t('year')}"
            zodiac_part = lunar_info['zodiac']
            date_part = f"| {lunar_info['month_name']}{lunar_info['day_name']}"
        else:
            year_part = f"{lunar_info['year_name']} {t('year')}".strip()
            zodiac_word = t('of')
            zodiac_part = f"{zodiac_word} {lunar_info['zodiac']}" if zodiac_word else lunar_info['zodiac']
            date_part = f"| {lunar_info['month_name']} {lunar_info['day_name']}"
        parts = [f"{icon} {year_part}", zodiac_part, date_part]
        if lunar_info["is_leap"]:
            if use_zh:
                parts.append("闰月")
            else:
                parts.append(t("leap_month"))
        return colorize("  ".join(parts), "yellow")

    def format_calendar_grid(self, year: int, month: int,
                              weeks: List[List[Tuple[int, int, int]]],
                              time_data: Optional[dict] = None) -> str:
        lines = [self.format_month_header(year, month)]
        if time_data:
            city = time_data.get("city", time_data.get("region", ""))
            tz = time_data.get("timezone", "")
            lines.append(self.format_time_line(city, tz))
        lines.append(self.format_weekday_headers())
        for week in weeks:
            lines.append(self.format_week(week))
        return "\n".join(lines)
