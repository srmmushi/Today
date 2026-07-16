"""Calendar generation and orchestration for terminal display."""

import calendar
from datetime import date
from typing import Any, Dict, List, Optional, Tuple

from core.calendar.formatter import CalendarFormatter
from utils.colors import ColorPrinter
from utils.terminal import TerminalHelper


class CalendarGenerator:
    """Generates and displays formatted calendar information."""

    def __init__(self, config: Optional[dict] = None):
        self.config = config or {}
        self.formatter = CalendarFormatter(config)
        self.printer = ColorPrinter()
        self.terminal = TerminalHelper()

    def generate_weeks(self, year: int, month: int,
                        week_start: str = "monday") -> List[List[Tuple[int, int, int]]]:
        cal = calendar.Calendar(firstweekday=0 if week_start == "monday" else 6)
        weeks = []
        for week in cal.monthdays2calendar(year, month):
            formatted_week = []
            for day_num, weekday in week:
                formatted_week.append((day_num, month, year) if day_num != 0 else (0, month, year))
            weeks.append(formatted_week)
        return weeks

    def display(self, year: Optional[int] = None, month: Optional[int] = None,
                show_lunar: bool = True, time_data: Optional[Dict[str, Any]] = None) -> None:
        today = date.today()
        year = year or today.year
        month = month or today.month

        weeks = self.generate_weeks(year, month, self.formatter.week_start)
        calendar_str = self.formatter.format_calendar_grid(year, month, weeks, time_data=time_data)
        print(calendar_str)

        if show_lunar and self.formatter.show_lunar:
            lunar_info = self.formatter.format_lunar_info(today.year, today.month, today.day)
            if lunar_info:
                print()
                print(lunar_info)

    def display_year(self, year: int) -> None:
        self.printer.header(f"Year {year}")
        print()
        for month in range(1, 13):
            self.display(year=year, month=month, show_lunar=False)
            if month < 12:
                print()
