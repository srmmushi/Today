"""Additional string formatting utilities."""

from datetime import datetime, date
from typing import Any, Dict


def format_date_range(start: date, end: date) -> str:
    if start == end:
        return start.strftime("%B %d, %Y")
    if start.month == end.month and start.year == end.year:
        return f"{start.strftime('%B %d')}-{end.strftime('%d, %Y')}"
    if start.year == end.year:
        return f"{start.strftime('%b %d')} - {end.strftime('%b %d, %Y')}"
    return f"{start.strftime('%b %d, %Y')} - {end.strftime('%b %d, %Y')}"


def truncate(text: str, max_length: int = 40, suffix: str = "...") -> str:
    if len(text) <= max_length:
        return text
    return text[:max_length - len(suffix)] + suffix


def pad_text(text: str, width: int, align: str = "left") -> str:
    if align == "left":
        return text.ljust(width)
    elif align == "right":
        return text.rjust(width)
    elif align == "center":
        return text.center(width)
    return text.ljust(width)


def format_duration(seconds: int) -> str:
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60
    parts = []
    if hours > 0:
        parts.append(f"{hours}h")
    if minutes > 0:
        parts.append(f"{minutes}m")
    if secs > 0 or not parts:
        parts.append(f"{secs}s")
    return " ".join(parts)


def timestamp_to_date(ts: int) -> str:
    return datetime.fromtimestamp(ts).strftime("%Y-%m-%d %H:%M:%S")


def dict_to_table_rows(data: Dict[str, Any], max_value_length: int = 50) -> list:
    rows = []
    for key, value in data.items():
        str_value = str(value)
        if len(str_value) > max_value_length:
            str_value = str_value[:max_value_length - 3] + "..."
        rows.append([key, str_value])
    return rows
