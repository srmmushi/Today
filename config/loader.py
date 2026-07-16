"""Configuration loader. Looks for today-config.toml in exe dir, then ~/.today/."""

import os
import sys
from pathlib import Path
from typing import Any, Dict, Optional

from config.defaults import DEFAULT_CONFIG
from config.validator import ConfigValidator

CONFIG_FILE = "today-config.toml"


def _get_exe_dir() -> Optional[Path]:
    if getattr(sys, 'frozen', False):
        return Path(sys.executable).parent.resolve()
    return None


def _get_config_path() -> Path:
    exe_dir = _get_exe_dir()
    if exe_dir:
        return exe_dir
    return Path.home() / ".today"


def _find_config_file() -> Optional[Path]:
    exe_dir = _get_exe_dir()
    if exe_dir:
        cf = exe_dir / CONFIG_FILE
        if cf.exists():
            return cf
        return cf
    home_cf = Path.home() / ".today" / CONFIG_FILE
    if home_cf.exists():
        return home_cf
    return None


def _generate_default_template(path: Path) -> str:
    from config.template_gen import gen_template
    content = gen_template()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return content


class ConfigLoader:
    """Loads and merges configuration from today-config.toml."""

    def __init__(self):
        self.validator = ConfigValidator(strict=False)
        self._cache: Optional[Dict[str, Any]] = None

    def load(self, config_path: Optional[str] = None) -> Dict[str, Any]:
        if self._cache is not None:
            return self._cache

        config = DEFAULT_CONFIG.copy()

        if config_path:
            custom_path = Path(config_path)
            if custom_path.exists():
                file_config = self._read_file(custom_path)
                config = self.validator.merge_with_defaults(file_config, config)
        else:
            auto_path = _find_config_file()
            if auto_path is not None and auto_path.exists():
                file_config = self._read_toml(auto_path)
                config = self.validator.merge_with_defaults(file_config, config)
            else:
                cfg_dir = _get_config_path()
                auto_path = cfg_dir / CONFIG_FILE
                _generate_default_template(auto_path)
                print(f"Config created: {auto_path}")

        cfg_dir = _get_config_path()
        self._config_dir = cfg_dir

        valid, errors, warnings = self.validator.validate(config)
        if not valid:
            from utils.colors import ColorPrinter
            printer = ColorPrinter()
            for err in errors:
                printer.warning(f"Config error: {err}")

        self._cache = config
        return config

    def _read_file(self, path: Path) -> Dict[str, Any]:
        ext = path.suffix.lower()
        if ext == ".toml":
            return self._read_toml(path)
        return {}

    def _read_toml(self, path: Path) -> Dict[str, Any]:
        import toml
        with open(path, "r", encoding="utf-8") as f:
            data = toml.load(f)
        return data if data is not None else {}

    def get(self, key: str, default: Any = None) -> Any:
        config = self._cache or self.load()
        parts = key.split(".")
        current = config
        for part in parts:
            if isinstance(current, dict):
                current = current.get(part)
            else:
                return default
            if current is None:
                return default
        return current

    def get_config_dir(self) -> Path:
        if not hasattr(self, '_config_dir'):
            self._config_dir = _get_config_path()
        return self._config_dir

    def reload(self) -> Dict[str, Any]:
        self._cache = None
        return self.load()
