"""ASCII art rendering with art library integration."""

import sys
from typing import Optional

from colorama import Fore, Style

from config.defaults import DEFAULT_FONT
from core.ascii.fonts import FontManager
from core.ascii.gradient import GradientRenderer
from core.ascii.colorizer import Colorizer
from utils.terminal import TerminalHelper


class AsciiRenderer:
    """Renders ASCII art titles with color effects."""

    def __init__(self, config: Optional[dict] = None):
        self.config = config or {}
        self.font_manager = FontManager()
        self.colorizer = Colorizer()
        self.terminal = TerminalHelper()

        display_config = self.config.get("today", {}).get("display", {})
        ascii_config = self.config.get("today", {}).get("ascii_art", {})

        self.default_font = display_config.get("font", DEFAULT_FONT)
        self.gradient_enabled = ascii_config.get("gradient_enabled", True)
        self.gradient_mode = ascii_config.get("gradient_mode", "char")
        gradient_theme = ascii_config.get("gradient_theme", "warm_cool")

        colors = GradientRenderer.get_named_gradient(gradient_theme) or GradientRenderer.get_default_gradient()
        custom_colors = ascii_config.get("gradient_colors", None)
        if custom_colors:
            resolved = []
            for c in custom_colors:
                resolved.append(getattr(Fore, c.upper(), Fore.WHITE))
            colors = resolved

        self.gradient = GradientRenderer(colors, mode=self.gradient_mode)

    def render_title(self, text: str, font_override: Optional[str] = None,
                     mode_override: Optional[str] = None) -> None:
        font = font_override or self.default_font
        font = self.font_manager.resolve_font(font)

        try:
            from art import text2art
            art_text = text2art(text, font=font)
            if self.gradient_enabled:
                actual_mode = mode_override or self.gradient_mode
                colored = self.gradient.apply_gradient_to_lines(art_text, mode=actual_mode)
                self._safe_print(colored)
            else:
                self._safe_print(art_text)
        except ImportError:
            self._fallback_render(text, font)
        except Exception:
            self._fallback_render(text, font)

    def _fallback_render(self, text: str, font: str) -> None:
        print(f"{Fore.CYAN}=== {text} ==={Style.RESET_ALL}")
        print(f"{Style.DIM}(font: {font}){Style.RESET_ALL}")

    def _safe_print(self, text: str) -> None:
        try:
            print(text)
        except UnicodeEncodeError:
            safe = text.encode(sys.stdout.encoding, errors='replace').decode(sys.stdout.encoding)
            print(safe)

    def render_text(self, text: str, font: Optional[str] = None) -> str:
        font = font or self.default_font
        font = self.font_manager.resolve_font(font)
        try:
            from art import text2art
            return text2art(text, font=font)
        except Exception:
            return text

    def list_all_fonts(self) -> None:
        fonts = self.font_manager.get_available_fonts()
        print(f"Available fonts ({len(fonts)}):")
        for i, font in enumerate(fonts, 1):
            marker = " (default)" if font == DEFAULT_FONT else ""
            print(f"  {i:3d}. {font}{marker}")
