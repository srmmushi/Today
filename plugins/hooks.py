"""Hook registry for plugin event system."""

from typing import Any, Callable, Dict, List

from plugins.base import BasePlugin


class HookRegistry:
    """Registry for hooks that plugins can attach to."""

    def __init__(self):
        self._hooks: Dict[str, List[Callable]] = {
            "before_render": [], "after_render": [],
            "before_calendar": [], "after_calendar": [],
            "before_fortune": [], "after_fortune": [],
            "before_weather": [], "after_weather": [],
            "on_startup": [], "on_shutdown": [], "on_error": [],
        }

    def register(self, hook_name: str, callback: Callable) -> None:
        if hook_name not in self._hooks:
            self._hooks[hook_name] = []
        self._hooks[hook_name].append(callback)

    def unregister(self, hook_name: str, callback: Callable) -> None:
        if hook_name in self._hooks:
            self._hooks[hook_name] = [cb for cb in self._hooks[hook_name] if cb is not callback]

    def trigger(self, hook_name: str, *args, **kwargs) -> List[Any]:
        results = []
        if hook_name in self._hooks:
            for callback in self._hooks[hook_name]:
                try:
                    results.append(callback(*args, **kwargs))
                except Exception:
                    pass
        return results

    def register_plugin(self, plugin: BasePlugin) -> None:
        hook_methods = {
            "on_before_render": "before_render", "on_after_render": "after_render",
            "on_before_calendar": "before_calendar", "on_after_calendar": "after_calendar",
            "on_before_fortune": "before_fortune", "on_after_fortune": "after_fortune",
            "on_before_weather": "before_weather", "on_after_weather": "after_weather",
            "on_startup": "on_startup", "on_shutdown": "on_shutdown", "on_error": "on_error",
        }
        for method_name, hook_name in hook_methods.items():
            if hasattr(plugin, method_name):
                method = getattr(plugin, method_name)
                if callable(method):
                    self.register(hook_name, method)

    def unregister_plugin(self, plugin_name: str) -> None:
        pass

    def list_hooks(self) -> Dict[str, int]:
        return {name: len(cbs) for name, cbs in self._hooks.items()}
