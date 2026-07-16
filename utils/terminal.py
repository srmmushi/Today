"""Terminal detection and screen utility functions."""

import os
import shutil
import sys


class TerminalHelper:
    """Helper for terminal capabilities and dimensions."""

    def __init__(self):
        self._width = self._detect_width()
        self._height = self._detect_height()
        self._color_support = self._detect_color_support()

    def _detect_width(self) -> int:
        try:
            return max(shutil.get_terminal_size().columns, 40)
        except (ValueError, OSError):
            return 80

    def _detect_height(self) -> int:
        try:
            return max(shutil.get_terminal_size().lines, 12)
        except (ValueError, OSError):
            return 24

    def _detect_color_support(self) -> int:
        if os.environ.get("TERM") == "dumb":
            return 8
        if os.environ.get("COLORTERM") in ("truecolor", "24bit"):
            return 16777216
        if os.environ.get("TERM") and "256" in os.environ["TERM"]:
            return 256
        return 16

    @property
    def width(self):
        return self._width

    @property
    def height(self):
        return self._height

    @property
    def has_color(self):
        return self._color_support >= 16

    @property
    def has_truecolor(self):
        return self._color_support >= 16777216

    def divider(self, char: str = "─", color: str = "blue") -> str:
        from utils.colors import colorize
        return colorize(char * self._width, color)

    def centered(self, text: str) -> str:
        padding = max(0, self._width - len(text)) // 2
        return " " * padding + text

    def clear_screen(self) -> None:
        os.system("cls" if sys.platform == "win32" else "clear")

    @staticmethod
    def supports_emoji() -> bool:
        if sys.platform == "win32":
            return os.environ.get("WT_SESSION") is not None
        return True
