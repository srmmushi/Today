"""Plugin loader — discovers .today manifests and loads plugin modules."""

import importlib
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

from plugins.interface import TodayPlugin, PluginContext
from utils.colors import ColorPrinter


def _get_exe_dir() -> Optional[Path]:
    if getattr(sys, 'frozen', False):
        return Path(sys.executable).parent.resolve()
    return None


def _find_plugin_dirs(config: Dict) -> List[Path]:
    """Determine directories to search for .today plugins."""
    dirs = []

    # 1. Exe directory
    exe_dir = _get_exe_dir()
    if exe_dir:
        dirs.append(exe_dir)

    # 2. Built-in plugins directory (in package)
    pkg_dir = Path(__file__).parent / "builtin"
    if pkg_dir.exists():
        dirs.append(pkg_dir)

    # 3. User home directory
    home_dir = Path.home() / ".today" / "plugins"
    dirs.append(home_dir)

    # 4. Config-specified plugin path
    extra = config.get("plugins", {}).get("plugin_dir", "")
    if extra:
        dirs.append(Path(extra))

    extra_paths = config.get("plugins", {}).get("plugin_path_extra", "")
    if extra_paths:
        for p in extra_paths.split(";"):
            dirs.append(Path(p.strip()))

    return dirs


def _find_today_files(dirs: List[Path]) -> List[Path]:
    """Scan directories for .today plugin manifests."""
    found = []
    seen = set()
    for d in dirs:
        if not d.exists():
            continue
        for f in d.iterdir():
            if f.suffix.lower() == ".today" and f.is_file():
                resolved = str(f.resolve())
                if resolved not in seen:
                    seen.add(resolved)
                    found.append(f)
    return found


def _read_manifest(path: Path) -> Optional[Dict]:
    """Read a .today manifest file (TOML format)."""
    try:
        import toml
        data = toml.load(str(path))
        return data
    except Exception:
        ColorPrinter().warning(f"Failed to read plugin manifest: {path}")
        return None


class PluginLoader:
    """Discovers .today manifests, loads plugin modules, and manages lifecycle."""

    def __init__(self, config: Dict[str, Any], args: Any):
        self.config = config
        self.args = args
        self.plugins: Dict[str, TodayPlugin] = {}
        self.printer = ColorPrinter()

    def load_all(self) -> List[TodayPlugin]:
        """Discover and load all plugins. Returns sorted list."""
        manifests = self._discover_manifests()
        for m in manifests:
            self._load_from_manifest(m)

        # Also load explicit imports from config
        self._load_import_plugins()

        # Also discover built-in modules
        self._discover_builtin_modules()

        return self.get_sorted()

    def _discover_manifests(self) -> List[Dict]:
        """Find all .today files and read their manifests."""
        dirs = _find_plugin_dirs(self.config)
        files = _find_today_files(dirs)
        manifests = []
        for f in files:
            data = _read_manifest(f)
            if data and "plugin" in data:
                data["_path"] = str(f.resolve())
                manifests.append(data)
        return manifests

    def _load_from_manifest(self, manifest: Dict) -> Optional[TodayPlugin]:
        """Load a plugin from its manifest."""
        try:
            info = manifest["plugin"]
            name = info.get("name", "")
            module_name = info.get("module", "")
            enabled = info.get("enabled", True)
            plugin_config = manifest.get("config", {})

            if not module_name:
                self.printer.warning(f"Plugin '{name}' has no module field, skipping")
                return None

            # Import the plugin module
            try:
                mod = importlib.import_module(module_name)
            except ImportError as e:
                self.printer.warning(f"Cannot import plugin module '{module_name}': {e}")
                return None

            # Look for a 'plugin' instance or TodayPlugin subclass
            plugin_instance = getattr(mod, "plugin", None)
            if plugin_instance is None:
                for attr_name in dir(mod):
                    attr = getattr(mod, attr_name)
                    if isinstance(attr, type) and issubclass(attr, TodayPlugin) and attr is not TodayPlugin:
                        plugin_instance = attr(plugin_config)
                        break

            if plugin_instance is None:
                self.printer.warning(f"No plugin found in module '{module_name}'")
                return None

            plugin_instance.name = name or plugin_instance.name
            plugin_instance.enabled = enabled
            plugin_instance._manifest_path = manifest.get("_path", "")

            self.plugins[plugin_instance.name] = plugin_instance
            return plugin_instance

        except Exception as e:
            self.printer.warning(f"Failed to load plugin: {e}")
            return None

    def _load_import_plugins(self):
        """Load plugins from config's import-plugin entries."""
        for key in ("import-plugin", "import_plugin", "import_plugin_files"):
            val = self.config.get("plugins", {}).get(key, "")
            if val:
                if isinstance(val, str):
                    paths = [p.strip() for p in val.replace(";", "\n").split("\n") if p.strip()]
                elif isinstance(val, list):
                    paths = val
                else:
                    continue
                for p in paths:
                    fpath = Path(p)
                    if not fpath.exists():
                        exe_dir = _get_exe_dir()
                        if exe_dir:
                            fpath = exe_dir / p
                    if fpath.exists() and fpath.suffix.lower() == ".today":
                        manifest = _read_manifest(fpath)
                        if manifest:
                            self._load_from_manifest(manifest)

    def _discover_builtin_modules(self):
        """Auto-discover built-in plugin modules not loaded yet."""
        try:
            import plugins.builtin
            import pkgutil
            prefix = "plugins.builtin."
            for finder, name, is_pkg in pkgutil.iter_modules(plugins.builtin.__path__, prefix=prefix):
                if name.endswith(".today"):
                    continue
                mod_name = name
                try:
                    mod = importlib.import_module(mod_name)
                    plugin_instance = getattr(mod, "plugin", None)
                    if plugin_instance and plugin_instance.name not in self.plugins:
                        self.plugins[plugin_instance.name] = plugin_instance
                except Exception:
                    pass
        except ImportError:
            pass

    def get_sorted(self) -> List[TodayPlugin]:
        """Return plugins sorted by priority, then by name."""
        plugins = list(self.plugins.values())
        plugins.sort(key=lambda p: (p.priority, p.name))
        return plugins

    def get_plugin(self, name: str) -> Optional[TodayPlugin]:
        return self.plugins.get(name)

    def list_plugins(self) -> List[Dict]:
        return [p.get_metadata() for p in self.plugins.values()]

    def create_context(self) -> PluginContext:
        """Create a PluginContext with shared state."""
        return PluginContext(
            config=self.config,
            args=self.args,
            cache={},
        )

    def _should_render(self, plugin: TodayPlugin) -> bool:
        """Centralized filter for --only and --no- flags."""
        if not plugin.enabled:
            return False

        a = self.args
        section = plugin.section

        # --*-only flags: only the matching section renders
        only_mode = False
        if getattr(a, 'ascii_only', None) and section == "ascii":
            return True
        if getattr(a, 'calendar_only', None) and section == "calendar":
            return True
        if getattr(a, 'fortune_only', None) and section == "fortune":
            return True
        if getattr(a, 'weather_only', None) and section == "weather":
            return True
        # If any --*-only flag is set, only the matching section renders
        if getattr(a, 'ascii_only', None) or getattr(a, 'calendar_only', None) or \
           getattr(a, 'fortune_only', None) or getattr(a, 'weather_only', None):
            return False

        # --no-* flags
        no_map = {"ascii": "no_ascii", "calendar": "no_calendar",
                  "fortune": "no_fortune", "weather": "no_weather"}
        no_attr = no_map.get(section)
        if no_attr and getattr(a, no_attr, None):
            return False

        # Order check: if order is specified, only render if section is in order
        order = getattr(a, 'order', None) or self.config.get("display", {}).get("order", "")
        if order and section not in order:
            return False

        return True

    def render_all(self, ctx: PluginContext) -> str:
        """Render all plugins in order, returning concatenated output."""
        parts = []
        for plugin in self.get_sorted():
            if not self._should_render(plugin):
                continue
            try:
                plugin.on_load(ctx)
                output = plugin.render(ctx)
                if output:
                    parts.append(output)
            except Exception as e:
                self.printer.warning(f"Plugin '{plugin.name}' error: {e}")
        return "\n\n".join(parts)
