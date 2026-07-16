"""Color output utilities for terminal display."""

import sys
from typing import Dict, Optional

from colorama import Fore, Back, Style, init

init(autoreset=True)

COLOR_MAP = {
    "red": Fore.RED, "green": Fore.GREEN, "yellow": Fore.YELLOW,
    "blue": Fore.BLUE, "magenta": Fore.MAGENTA, "cyan": Fore.CYAN,
    "white": Fore.WHITE, "black": Fore.BLACK,
    "lightred_ex": Fore.LIGHTRED_EX, "lightgreen_ex": Fore.LIGHTGREEN_EX,
    "lightyellow_ex": Fore.LIGHTYELLOW_EX, "lightblue_ex": Fore.LIGHTBLUE_EX,
    "lightmagenta_ex": Fore.LIGHTMAGENTA_EX, "lightcyan_ex": Fore.LIGHTCYAN_EX,
    "lightwhite_ex": Fore.LIGHTWHITE_EX,
}


def resolve_color(name: str, color_config: Optional[Dict] = None) -> str:
    if color_config and name in color_config:
        name = color_config[name]
    return COLOR_MAP.get(name.lower(), Fore.RED)


class ColorPrinter:
    """Handles colored terminal output with consistent styling."""

    @staticmethod
    def success(message: str, **kwargs) -> None:
        print(f"{Fore.GREEN}{message}{Style.RESET_ALL}", **kwargs)

    @staticmethod
    def error(message: str, **kwargs) -> None:
        print(f"{Fore.RED}{message}{Style.RESET_ALL}", file=sys.stderr, **kwargs)

    @staticmethod
    def info(message: str, **kwargs) -> None:
        print(f"{Fore.CYAN}{message}{Style.RESET_ALL}", **kwargs)

    @staticmethod
    def warning(message: str, **kwargs) -> None:
        print(f"{Fore.YELLOW}{message}{Style.RESET_ALL}", **kwargs)

    @staticmethod
    def header(message: str, **kwargs) -> None:
        print(f"{Fore.WHITE}{Style.BRIGHT}{message}{Style.RESET_ALL}", **kwargs)

    @staticmethod
    def muted(message: str, **kwargs) -> None:
        print(f"{Style.DIM}{message}{Style.RESET_ALL}", **kwargs)

    @staticmethod
    def custom(message: str, color: str, **kwargs) -> None:
        code = COLOR_MAP.get(color.lower(), Fore.WHITE)
        print(f"{code}{message}{Style.RESET_ALL}", **kwargs)

    @staticmethod
    def gradient_text(text: str, colors: Optional[list] = None) -> None:
        if colors is None:
            colors = [Fore.RED, Fore.YELLOW, Fore.GREEN, Fore.CYAN, Fore.BLUE, Fore.MAGENTA]
        lines = text.split("\n")
        for line in lines:
            colored_line = ""
            for i, char in enumerate(line):
                if char.strip():
                    colored_line += f"{colors[i % len(colors)]}{char}"
                else:
                    colored_line += char
            print(f"{colored_line}{Style.RESET_ALL}")


def colorize(text: str, color: str = "white", bold: bool = False) -> str:
    code = COLOR_MAP.get(color, Fore.WHITE)
    bold_code = Style.BRIGHT if bold else ""
    return f"{bold_code}{code}{text}{Style.RESET_ALL}"
