"""Plugin manager. Loads plugins from builtin modules and .toml files in exe dir."""

import importlib
import pkgutil
from pathlib import Path
from typing import Any, Dict, List, Optional

from plugins.base import BasePlugin
from plugins.hooks import HookRegistry
from utils.colors import ColorPrinter


def _get_exe_dir() -> Optional[Path]:
    import sys
    if getattr(sys, 'frozen', False):
        return Path(sys.executable).parent.resolve()
    return None


class PluginManager:
    """Manages plugin lifecycle: discovery, loading, execution."""

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        self.config = config or {}
        self.plugins: Dict[str, BasePlugin] = {}
        self.hooks = HookRegistry()
        self.printer = ColorPrinter()
        self._discovered = False

    def discover(self, plugin_paths: Optional[List[str]] = None) -> None:
        if self._discovered:
            return
        paths = plugin_paths or ["plugins.builtin"]
        for path in paths:
            try:
                module = importlib.import_module(path)
                if hasattr(module, "__path__"):
                    for finder, name, is_pkg in pkgutil.iter_modules(module.__path__, prefix=f"{path}."):
                        self._load_plugin_module(name)
            except ImportError:
                pass

        plugin_files = self.config.get("plugins", {}).get("files", [])
        if plugin_files:
            exe_dir = _get_exe_dir()
            if exe_dir:
                for fname in plugin_files:
                    fpath = exe_dir / fname
                    if fpath.exists():
                        self._load_plugin_toml(fpath)

        self._discovered = True

    def _load_plugin_module(self, module_name: str) -> None:
        try:
            module = importlib.import_module(module_name)
            for attr_name in dir(module):
                attr = getattr(module, attr_name)
                if isinstance(attr, type) and issubclass(attr, BasePlugin) and attr is not BasePlugin:
                    self.register(attr(self.config))
        except Exception as e:
            self.printer.warning(f"Failed to load plugin {module_name}: {e}")

    def _load_plugin_toml(self, path: Path) -> None:
        try:
            import toml
            data = toml.load(str(path))
            plugin_name = data.get("plugin", {}).get("name", path.stem)
            self.printer.info(f"Plugin config loaded: {plugin_name} ({path.name})")
        except Exception as e:
            self.printer.warning(f"Failed to load plugin config {path.name}: {e}")

    def register(self, plugin: BasePlugin) -> None:
        self.plugins[plugin.name] = plugin
        self.hooks.register_plugin(plugin)

    def unregister(self, plugin_name: str) -> None:
        if plugin_name in self.plugins:
            self.plugins[plugin_name].cleanup()
            self.hooks.unregister_plugin(plugin_name)
            del self.plugins[plugin_name]

    def execute_all(self, context: Dict[str, Any]) -> Dict[str, Any]:
        results = {}
        for name, plugin in self.plugins.items():
            if plugin.enabled:
                try:
                    plugin.initialize()
                    results[name] = plugin.execute(context)
                    plugin.cleanup()
                except Exception as e:
                    results[name] = {"error": str(e)}
        return results

    def get_plugin(self, name: str) -> Optional[BasePlugin]:
        return self.plugins.get(name)

    def list_plugins(self) -> List[Dict[str, Any]]:
        return [p.get_metadata() for p in self.plugins.values()]
