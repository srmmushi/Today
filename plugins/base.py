"""Base plugin class for extensibility."""

from abc import ABC, abstractmethod
from typing import Any, Dict, Optional


class BasePlugin(ABC):
    """Abstract base class for all Today plugins."""

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        self.config = config or {}
        self.name: str = self.__class__.__name__
        self.version: str = "0.1.0"
        self.enabled: bool = True

    @abstractmethod
    def initialize(self) -> None:
        pass

    @abstractmethod
    def execute(self, context: Dict[str, Any]) -> Dict[str, Any]:
        pass

    def cleanup(self) -> None:
        pass

    def get_metadata(self) -> Dict[str, Any]:
        return {"name": self.name, "version": self.version, "enabled": self.enabled, "class": self.__class__.__name__}

    def set_config(self, config: Dict[str, Any]) -> None:
        self.config.update(config)
