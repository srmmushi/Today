"""Date highlighting logic for calendar display."""

from datetime import date

from colorama import Fore, Back, Style


class DateHighlighter:
    """Handles visual highlighting of dates in calendar output."""

    def __init__(self, highlight_today: bool = True):
        self.highlight_today = highlight_today
        self.today = date.today()

    def is_today(self, year: int, month: int, day: int) -> bool:
        return (self.highlight_today and year == self.today.year
                and month == self.today.month and day == self.today.day)

    def highlight(self, text: str, year: int, month: int, day: int) -> str:
        if self.is_today(year, month, day):
            return f"{Back.YELLOW}{Fore.BLACK}{text}{Style.RESET_ALL}"
        return text

    def get_today_style(self) -> str:
        return f"{Back.YELLOW}{Fore.BLACK}"

    def get_weekend_style(self) -> str:
        return f"{Fore.RED}"

    def get_normal_style(self) -> str:
        return f"{Fore.WHITE}"

    def format_day_number(self, day: int, year: int, month: int) -> str:
        day_str = f"{day:2d}"
        if self.is_today(year, month, day):
            return f"{Back.YELLOW}{Fore.BLACK}{day_str}{Style.RESET_ALL}"
        return day_str
