"""Command dispatcher — routes special commands, returns None for plugin-based render."""

from typing import Any, Dict, Optional
from pathlib import Path

from config.loader import ConfigLoader
from config.defaults import DEFAULT_FONT
from utils.colors import ColorPrinter
from utils.icons import IconManager
from utils.terminal import TerminalHelper


class CommandDispatcher:
    def __init__(self, args, config: Optional[Dict[str, Any]] = None):
        self.args = args
        self.config = config or {}
        self.printer = ColorPrinter()
        self.terminal = TerminalHelper()
        self.font = self._resolve_font()
        self._apply_args_to_config()

    def _apply_args_to_config(self) -> None:
        a = self.args
        if a.no_color:
            from colorama import Style
        if a.no_emoji or a.no_icons:
            self.config.setdefault("today", {}).setdefault("display", {})["show_icons"] = False
        if a.theme:
            self.config["today"]["display"]["color_theme"] = a.theme
        if a.order:
            self.config["today"]["display"]["order"] = a.order
        if a.gradient_mode:
            self.config["today"]["ascii_art"]["gradient_mode"] = a.gradient_mode
        if a.gradient_theme:
            self.config["today"]["ascii_art"]["gradient_theme"] = a.gradient_theme
        if a.weather_source:
            self.config["today"]["weather"]["source"] = a.weather_source
        if a.unit:
            self.config["today"]["weather"]["unit"] = a.unit
        if a.wind_unit:
            self.config["today"]["weather"]["wind_unit"] = a.wind_unit
        if a.algorithm:
            self.config["today"]["fortune"]["algorithm"] = a.algorithm
        if a.fortune_detail:
            self.config["today"]["fortune"]["detail_level"] = a.fortune_detail
        if a.zodiac_type:
            self.config["today"]["fortune"]["zodiac_type"] = a.zodiac_type
        if a.week_start:
            self.config["today"]["calendar"]["week_start"] = a.week_start
        if a.lunar_format:
            self.config["today"]["calendar"]["lunar_format"] = a.lunar_format
        if a.calendar_style:
            self.config["today"]["calendar"]["calendar_style"] = a.calendar_style
        if a.offline:
            self.config.setdefault("today", {}).setdefault("output", {})["use_cache"] = True
        if a.no_cache:
            self.config["today"]["output"]["use_cache"] = False
        if a.cache_ttl:
            self.config["today"]["output"]["cache_ttl"] = a.cache_ttl
        if a.language:
            self.config["today"]["language"]["locale"] = a.language
            self.config["today"]["language"]["lang"] = a.language
        if a.timezone:
            self.config["today"]["language"]["timezone"] = a.timezone
        if a.emoji_style:
            self.config["today"]["display"]["icon_style"] = a.emoji_style
        if a.icon_style:
            self.config["today"]["display"]["icon_style"] = a.icon_style
        if a.border_style:
            self.config["today"]["display"]["border_style"] = a.border_style
        if a.align:
            self.config["today"]["display"]["align"] = a.align
        if a.width:
            self.config["today"]["display"]["width"] = a.width

    def _resolve_font(self) -> str:
        if self.args.font:
            return self.args.font
        display = self.config.get("today", {}).get("display", {})
        return display.get("ascii_font", display.get("font", DEFAULT_FONT))

    def dispatch(self) -> Optional[int]:
        """Handle special commands. Return None for normal plugin rendering."""
        a = self.args

        if a.version:
            from __init__ import __version__
            print(f"Today CLI v{__version__}")
            return 0

        if a.config_list:
            self._list_config_keys()
            return 0

        if a.config_list_file:
            self._list_config_file()
            return 0

        if a.config_path:
            self._show_config_path()
            return 0

        if a.config_edit:
            self._edit_config()
            return 0

        if a.config_set:
            self._config_set(a.config_set)
            return 0

        if a.config_remove:
            self._config_remove(a.config_remove)
            return 0

        if a.list_fonts:
            self._list_fonts()
            return 0

        if a.list_plugins:
            self._list_plugins()
            return 0

        if a.help_all:
            self._show_extended_help()
            return 0

        if a.verbose or a.debug:
            self.printer.info(f"Verbose mode: ON" if a.verbose else f"Debug mode: ON")
            self.printer.info(f"Font: {self.font}")
            self.printer.info(f"Terminal: {self.terminal.width}x{self.terminal.height}")

        # Return None — let __main__.py run plugin-based rendering
        return None

    def _get_config_file_path(self) -> Path:
        from config.loader import _get_config_path, CONFIG_FILE
        return _get_config_path() / CONFIG_FILE

    def _list_config_keys(self) -> None:
        from config.defaults import DEFAULT_CONFIG
        flat = []
        def _flatten(d, prefix=""):
            for k, v in d.items():
                fk = f"{prefix}.{k}" if prefix else k
                if isinstance(v, dict):
                    _flatten(v, fk)
                else:
                    flat.append(fk)
        _flatten({"today": DEFAULT_CONFIG.get("today", {})})
        self.printer.header(f"Available config keys ({len(flat)}):")
        for k in sorted(flat):
            print(f"  {k}")
        print()
        self.printer.info("Use: today --config-set <key>=<value>")
        self.printer.info("Example: today --config-set language.lang=zh")

    def _list_config_file(self) -> None:
        cfg_path = self._get_config_file_path()
        if not cfg_path.exists():
            self.printer.warning(f"No config file found at {cfg_path}")
            return
        try:
            content = cfg_path.read_text(encoding="utf-8")
            self.printer.header(f"Config file: {cfg_path}")
            print(content)
        except Exception as e:
            self.printer.error(f"Failed to read config: {e}")

    def _show_config_path(self) -> None:
        cfg_path = self._get_config_file_path()
        print(cfg_path)

    def _edit_config(self) -> None:
        cfg_path = self._get_config_file_path()
        if not cfg_path.exists():
            cfg_path.parent.mkdir(parents=True, exist_ok=True)
            cfg_path.write_text("# Today CLI Configuration\n# See: today --config-list\n", encoding="utf-8")
        import subprocess, os
        editor = os.environ.get("EDITOR", os.environ.get("VISUAL", "notepad.exe"))
        subprocess.call([editor, str(cfg_path)])

    def _config_set(self, kv: str) -> None:
        if "=" not in kv:
            self.printer.error("Usage: --config-set key=value (e.g. language.lang=zh)")
            return
        key, value = kv.split("=", 1)
        key = key.strip(); value = value.strip()
        cfg_path = self._get_config_file_path()
        cfg_path.parent.mkdir(parents=True, exist_ok=True)
        if not cfg_path.exists():
            cfg_path.write_text("# Today CLI Configuration\n", encoding="utf-8")
        lines = cfg_path.read_text(encoding="utf-8").splitlines(keepends=True)
        parts = key.split(".")
        section = parts[0] if len(parts) > 1 else ""
        field = parts[-1] if len(parts) > 1 else parts[0]
        if value.lower() in ("true", "yes", "1"):
            fmt_val = "true"
        elif value.lower() in ("false", "no", "0"):
            fmt_val = "false"
        elif value.isdigit() or value.replace(".", "", 1).replace("-", "", 1).isdigit():
            fmt_val = value
        else:
            fmt_val = f'"{value}"'
        new_line = f'{field} = {fmt_val}\n'
        found = False
        in_section = section == ""
        result = []
        for line in lines:
            stripped = line.strip()
            if stripped.startswith("[") and stripped.endswith("]"):
                in_section = stripped.strip("[]").strip() == section
                result.append(line)
                continue
            if in_section and stripped.lstrip("#").strip().startswith(f"{field} ="):
                if stripped.startswith("#"):
                    result.append(line)
                    result.append(new_line)
                else:
                    result.append(new_line)
                found = True
                continue
            result.append(line)
        if not found:
            if section and not any(l.strip().startswith(f"[{section}]") for l in lines):
                result.append(f"\n[{section}]\n")
            result.append(new_line)
        cfg_path.write_text("".join(result), encoding="utf-8")
        self.printer.success(f"Set {key}={value} in {cfg_path}")

    def _config_remove(self, key: str) -> None:
        key = key.strip()
        cfg_path = self._get_config_file_path()
        if not cfg_path.exists():
            self.printer.warning("No config file found")
            return
        lines = cfg_path.read_text(encoding="utf-8").splitlines(keepends=True)
        parts = key.split(".")
        section = parts[0] if len(parts) > 1 else ""
        field = parts[-1] if len(parts) > 1 else parts[0]
        in_section = section == ""
        found = False
        result = []
        for line in lines:
            stripped = line.strip()
            if stripped.startswith("[") and stripped.endswith("]"):
                in_section = stripped.strip("[]").strip() == section
                result.append(line)
                continue
            if in_section and not stripped.startswith("#") and stripped.startswith(f"{field} ="):
                found = True
                continue
            result.append(line)
        if found:
            cfg_path.write_text("".join(result), encoding="utf-8")
            self.printer.success(f"Removed {key} from {cfg_path}")
        else:
            self.printer.warning(f"Key not found: {key}")

    def _list_fonts(self) -> None:
        try:
            from art import FONT_NAMES
        except ImportError:
            self.printer.error("art module not installed. Run: pip install art")
            return
        font_list = sorted(FONT_NAMES)
        self.printer.header(f"Available fonts ({len(font_list)} total):")
        for i in range(0, len(font_list), 4):
            batch = font_list[i:i + 4]
            print("  ".join(f"{f:<20}" for f in batch))
        print()
        self.printer.info(f"Default font: {DEFAULT_FONT}")
        from core.ascii.gradient import GradientRenderer
        self.printer.info(f"Gradient modes: {', '.join(GradientRenderer.list_modes())}")
        self.printer.info(f"Gradient themes: {', '.join(GradientRenderer.list_themes())}")

    def _list_plugins(self) -> None:
        from plugins.loader import PluginLoader
        loader = PluginLoader(self.config, self.args)
        loader.load_all()
        plugins = loader.list_plugins()
        if plugins:
            self.printer.header("Available plugins:")
            for p in plugins:
                print(f"  {p['name']} v{p['version']} {'[enabled]' if p['enabled'] else '[disabled]'}")
        else:
            self.printer.info("No plugins found.")

    def _show_extended_help(self) -> None:
        print("Today CLI - Extended Help")
        print()
        print("Configuration:")
        print("  --config                    Config file path")
        print("  --config-list               List all available config keys")
        print("  --config-list-file          Show current config file contents")
        print("  --config-set key=value      Set a config value")
        print("  --config-remove key         Remove a config key")
        print("  --config-path               Show config file path")
        print("  --config-edit               Open config in editor")
        print()
        print("Plugins:")
        print("  --list-plugins              List installed plugins")
        print("  Plugins use .today format")
        print()
        from cli.arguments import ArgumentDefinitions
        count = ArgumentDefinitions().count()
        print(f"Total CLI parameters: {count}")
