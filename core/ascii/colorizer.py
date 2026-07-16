"""Colorizer for ASCII art output with multiple coloring strategies."""

from typing import List, Optional

from colorama import Fore, Back, Style


class Colorizer:
    """Applies various coloring strategies to ASCII art text."""

    def __init__(self, color_theme: str = "auto"):
        self.color_theme = color_theme
        self._color_map = self._build_color_map()

    def _build_color_map(self) -> dict:
        return {
            "red": Fore.RED, "green": Fore.GREEN, "yellow": Fore.YELLOW,
            "blue": Fore.BLUE, "magenta": Fore.MAGENTA, "cyan": Fore.CYAN,
            "white": Fore.WHITE, "black": Fore.BLACK,
            "lightred": Fore.LIGHTRED_EX, "lightgreen": Fore.LIGHTGREEN_EX,
            "lightyellow": Fore.LIGHTYELLOW_EX, "lightblue": Fore.LIGHTBLUE_EX,
            "lightmagenta": Fore.LIGHTMAGENTA_EX, "lightcyan": Fore.LIGHTCYAN_EX,
            "lightwhite": Fore.LIGHTWHITE_EX,
            "red_bg": Back.RED, "green_bg": Back.GREEN, "yellow_bg": Back.YELLOW,
            "blue_bg": Back.BLUE, "magenta_bg": Back.MAGENTA, "cyan_bg": Back.CYAN,
        }

    def solid_color(self, text: str, color: str = "cyan") -> str:
        return f"{self._color_map.get(color, Fore.CYAN)}{text}{Style.RESET_ALL}"

    def rainbow(self, text: str) -> str:
        rainbow_colors = [
            Fore.RED, Fore.LIGHTRED_EX, Fore.YELLOW, Fore.GREEN,
            Fore.LIGHTGREEN_EX, Fore.CYAN, Fore.BLUE, Fore.LIGHTBLUE_EX, Fore.MAGENTA,
        ]
        result = ""
        char_index = 0
        for char in text:
            if char == "\n":
                result += char
                continue
            result += f"{rainbow_colors[char_index % len(rainbow_colors)]}{char}"
            char_index += 1
        return f"{result}{Style.RESET_ALL}"

    def alternating_colors(self, text: str, colors: Optional[List[str]] = None) -> str:
        if colors is None:
            colors = ["cyan", "yellow", "magenta", "green"]
        lines = text.split("\n")
        result_lines = []
        for i, line in enumerate(lines):
            color = self._color_map.get(colors[i % len(colors)], Fore.WHITE)
            result_lines.append(f"{color}{line}{Style.RESET_ALL}")
        return "\n".join(result_lines)

    def colorize_by_keyword(self, text: str, keyword_color_map: dict) -> str:
        result = text
        for keyword, color in keyword_color_map.items():
            result = result.replace(keyword, f"{self._color_map.get(color, Fore.WHITE)}{keyword}{Style.RESET_ALL}")
        return result

    def apply_theme(self, text: str, theme: Optional[str] = None) -> str:
        theme = theme or self.color_theme
        themes = {
            "dark": lambda t: self.solid_color(t, "cyan"),
            "light": lambda t: self.solid_color(t, "blue"),
            "rainbow": self.rainbow,
            "neon": lambda t: self.alternating_colors(t, ["magenta", "cyan", "green"]),
            "fire": lambda t: self.alternating_colors(t, ["red", "yellow", "lightred"]),
            "ocean": lambda t: self.alternating_colors(t, ["cyan", "blue", "lightcyan"]),
            "forest": lambda t: self.alternating_colors(t, ["green", "lightgreen", "yellow"]),
        }
        return themes.get(theme, themes["dark"])(text)
