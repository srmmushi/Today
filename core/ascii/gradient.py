"""Gradient color rendering for ASCII art with multiple modes."""

import random
from typing import List, Optional

from colorama import Fore, Style


GRADIENT_WARM_COOL = [
    Fore.RED, Fore.LIGHTRED_EX, Fore.YELLOW, Fore.LIGHTYELLOW_EX,
    Fore.GREEN, Fore.LIGHTGREEN_EX, Fore.CYAN, Fore.LIGHTCYAN_EX,
    Fore.BLUE, Fore.LIGHTBLUE_EX, Fore.MAGENTA, Fore.LIGHTMAGENTA_EX,
]
GRADIENT_SUNSET = [Fore.RED, Fore.LIGHTRED_EX, Fore.MAGENTA, Fore.LIGHTMAGENTA_EX, Fore.BLUE, Fore.LIGHTBLUE_EX]
GRADIENT_OCEAN = [Fore.CYAN, Fore.LIGHTCYAN_EX, Fore.BLUE, Fore.LIGHTBLUE_EX, Fore.GREEN, Fore.LIGHTGREEN_EX]
GRADIENT_FIRE = [Fore.LIGHTYELLOW_EX, Fore.YELLOW, Fore.LIGHTRED_EX, Fore.RED, Fore.LIGHTMAGENTA_EX, Fore.MAGENTA]
GRADIENT_NEON = [Fore.MAGENTA, Fore.LIGHTMAGENTA_EX, Fore.CYAN, Fore.LIGHTCYAN_EX, Fore.GREEN, Fore.LIGHTGREEN_EX]
GRADIENT_PASTEL = [Fore.LIGHTRED_EX, Fore.LIGHTYELLOW_EX, Fore.LIGHTGREEN_EX, Fore.LIGHTCYAN_EX, Fore.LIGHTBLUE_EX, Fore.LIGHTMAGENTA_EX]


class GradientRenderer:
    """Renders text with gradient color effects in multiple modes."""

    def __init__(self, colors: Optional[List[str]] = None, mode: str = "char"):
        self.colors = colors or GRADIENT_WARM_COOL
        self.mode = mode

    def set_mode(self, mode: str) -> None:
        self.mode = mode

    def set_colors(self, colors: List[str]) -> None:
        self.colors = colors

    def apply_gradient_to_lines(self, text: str, color_list: Optional[List[str]] = None,
                                 mode: Optional[str] = None) -> str:
        colors = color_list or self.colors
        actual_mode = mode or self.mode

        if actual_mode == "solid":
            return self._mode_solid(text, colors)
        elif actual_mode == "line":
            return self._mode_line(text, colors)
        elif actual_mode == "word":
            return self._mode_word(text, colors)
        elif actual_mode == "rainbow":
            return self._mode_rainbow(text)
        elif actual_mode == "random":
            return self._mode_random(text, colors)
        else:
            return self._mode_char(text, colors)

    def _mode_solid(self, text: str, colors: List[str]) -> str:
        color = colors[0] if colors else Fore.CYAN
        lines = text.split("\n")
        result = []
        for line in lines:
            if line.strip():
                result.append(f"{color}{line}{Style.RESET_ALL}")
            else:
                result.append(line)
        return "\n".join(result)

    def _mode_line(self, text: str, colors: List[str]) -> str:
        lines = text.split("\n")
        result = []
        for i, line in enumerate(lines):
            if line.strip():
                c = colors[i % len(colors)]
                result.append(f"{c}{line}{Style.RESET_ALL}")
            else:
                result.append(line)
        return "\n".join(result)

    def _mode_char(self, text: str, colors: List[str]) -> str:
        result = ""
        idx = 0
        for ch in text:
            if ch == "\n":
                result += ch
            elif ch.strip():
                c = colors[idx % len(colors)]
                result += f"{c}{ch}"
                idx += 1
            else:
                result += ch
        return f"{result}{Style.RESET_ALL}"

    def _mode_word(self, text: str, colors: List[str]) -> str:
        words = text.split(" ")
        result = []
        for i, w in enumerate(words):
            if w.strip():
                c = colors[i % len(colors)]
                result.append(f"{c}{w}{Style.RESET_ALL}")
            else:
                result.append(w)
        return " ".join(result)

    def _mode_rainbow(self, text: str) -> str:
        rainbow = [
            Fore.RED, Fore.LIGHTRED_EX, Fore.YELLOW, Fore.GREEN,
            Fore.LIGHTGREEN_EX, Fore.CYAN, Fore.BLUE, Fore.LIGHTBLUE_EX, Fore.MAGENTA,
        ]
        return self._mode_char(text, rainbow)

    def _mode_random(self, text: str, colors: List[str]) -> str:
        result = ""
        for ch in text:
            if ch == "\n":
                result += ch
            elif ch.strip():
                c = random.choice(colors)
                result += f"{c}{ch}"
            else:
                result += ch
        return f"{result}{Style.RESET_ALL}"

    def render_line_gradient(self, line: str, line_index: int, total_lines: int) -> str:
        if total_lines <= 1:
            color = self.colors[0]
        else:
            color_index = int((line_index / (total_lines - 1)) * (len(self.colors) - 1))
            color_index = min(color_index, len(self.colors) - 1)
            color = self.colors[color_index]
        return f"{color}{line}{Style.RESET_ALL}"

    @staticmethod
    def get_default_gradient() -> List[str]:
        return GRADIENT_WARM_COOL

    @staticmethod
    def get_named_gradient(name: str) -> Optional[List[str]]:
        gradients = {
            "warm_cool": GRADIENT_WARM_COOL, "sunset": GRADIENT_SUNSET,
            "ocean": GRADIENT_OCEAN, "fire": GRADIENT_FIRE,
            "neon": GRADIENT_NEON, "pastel": GRADIENT_PASTEL,
        }
        return gradients.get(name.lower())

    @staticmethod
    def list_modes() -> List[str]:
        return ["char", "line", "word", "solid", "rainbow", "random"]

    @staticmethod
    def list_themes() -> List[str]:
        return ["warm_cool", "sunset", "ocean", "fire", "neon", "pastel"]
