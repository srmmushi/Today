"""Plugin interface — base class for all Today plugins."""

from typing import Any, Dict, List, Optional


class PluginContext:
    """Context object passed to each plugin during rendering.

    Provides access to config, CLI args, cache, and shared state.
    Plugins can read/write sections for ordering and dependency resolution.
    """

    def __init__(self, config: Dict[str, Any], args: Any, cache: Optional[Dict] = None):
        self.config = config
        self.args = args
        self.cache = cache or {}
        self.sections: Dict[str, str] = {}

    def get(self, key: str, default: Any = None) -> Any:
        return self.config.get(key, default)

    def has(self, key: str) -> bool:
        return key in self.config


class TodayPlugin:
    """Base class that all Today plugins must subclass.

    Attributes:
        name: Unique plugin name (matched to .today manifest).
        version: Plugin version string.
        description: Human-readable description.
        author: Plugin author name.
        enabled: Whether the plugin is active.
        section: The output section name (used for ordering).
        priority: Display priority (lower = displayed first).
    """

    name: str = ""
    version: str = "1.0.0"
    description: str = ""
    author: str = "Today CLI"
    enabled: bool = True
    section: str = ""
    priority: int = 100

    def __init__(self, config: Optional[Dict] = None):
        self.config = config or {}

    def on_load(self, ctx: PluginContext) -> None:
        """Called once when the plugin is first loaded.

        Use this to initialize resources, validate configuration,
        or register hooks.
        """

    def on_unload(self) -> None:
        """Called when the plugin is being unloaded.

        Clean up any resources (file handles, network connections, etc).
        """

    def render(self, ctx: PluginContext) -> str:
        """Render this plugin's output section.

        Returns the string content to be displayed for this section.
        Return an empty string if the section should not be displayed.
        """
        return ""

    def get_metadata(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "version": self.version,
            "description": self.description,
            "author": self.author,
            "enabled": self.enabled,
            "section": self.section,
            "priority": self.priority,
        }

    def fetch_api(self, url: str, method: str = "GET", **kwargs) -> Optional[Dict]:
        """Convenience method for plugins to make API calls.

        Uses the shared requests Session with configured timeouts.
        """
        import requests
        try:
            timeout = kwargs.pop("timeout", 10)
            session = kwargs.pop("session", None)
            if session is None:
                session = requests.Session()
            resp = session.request(method, url, timeout=timeout, **kwargs)
            resp.raise_for_status()
            return resp.json()
        except Exception:
            return None

    def read_file(self, path: str) -> Optional[str]:
        """Read a file from the filesystem."""
        try:
            from pathlib import Path
            p = Path(path)
            if p.exists():
                return p.read_text(encoding="utf-8")
        except Exception:
            return None
        return None

    def write_file(self, path: str, content: str) -> bool:
        """Write content to a file."""
        try:
            from pathlib import Path
            Path(path).parent.mkdir(parents=True, exist_ok=True)
            Path(path).write_text(content, encoding="utf-8")
            return True
        except Exception:
            return False
        return False
