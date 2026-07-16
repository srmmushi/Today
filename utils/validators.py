"""Input validation utilities."""

import re
from datetime import datetime
from typing import Optional, Tuple


class InputValidator:
    """Validates user input for various command options."""

    @staticmethod
    def validate_year(year: Optional[int]) -> int:
        if year is None:
            return datetime.now().year
        if not isinstance(year, int) or year < 1 or year > 9999:
            raise ValueError(f"Invalid year: {year}. Must be between 1 and 9999.")
        return year

    @staticmethod
    def validate_month(month: Optional[int]) -> int:
        if month is None:
            return datetime.now().month
        if not isinstance(month, int) or month < 1 or month > 12:
            raise ValueError(f"Invalid month: {month}. Must be between 1 and 12.")
        return month

    @staticmethod
    def validate_day(year: int, month: int, day: Optional[int]) -> int:
        from calendar import monthrange
        if day is None:
            return datetime.now().day
        _, max_day = monthrange(year, month)
        if not isinstance(day, int) or day < 1 or day > max_day:
            raise ValueError(
                f"Invalid day: {day}. Must be between 1 and {max_day} for {year}/{month}."
            )
        return day

    @staticmethod
    def validate_city(city: Optional[str]) -> Optional[str]:
        if city is None:
            return None
        city = city.strip()
        if len(city) < 1:
            return None
        if not re.match(r"^[a-zA-Z\s\-']+$", city):
            raise ValueError(f"Invalid city name: {city}. Use only letters, spaces, hyphens.")
        return city

    @staticmethod
    def validate_font(font_name: str) -> Tuple[bool, str]:
        from art import FONT_NAMES
        if font_name in FONT_NAMES:
            return True, font_name
        return False, f"Font '{font_name}' not found. Use --list-fonts to see available fonts."

    @staticmethod
    def validate_config_path(path: str) -> bool:
        from pathlib import Path
        return Path(path).exists() and Path(path).is_file()

    @staticmethod
    def is_valid_date_string(date_str: str) -> bool:
        try:
            datetime.strptime(date_str, "%Y-%m-%d")
            return True
        except ValueError:
            return False
