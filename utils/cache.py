"""Simple file-based caching utility for weather and API data."""

import json
import os
import time
from pathlib import Path
from typing import Any, Optional


CACHE_DIR = Path.home() / ".today" / "cache"
DEFAULT_TTL = 1800


class CacheManager:
    """Manages cached data with TTL support."""

    def __init__(self, cache_dir: Optional[Path] = None, ttl: int = DEFAULT_TTL):
        self.cache_dir = cache_dir or CACHE_DIR
        self.ttl = ttl
        self._ensure_cache_dir()

    def _ensure_cache_dir(self) -> None:
        self.cache_dir.mkdir(parents=True, exist_ok=True)

    def _get_cache_path(self, key: str) -> Path:
        sanitized = key.replace("/", "_").replace(":", "_").replace(" ", "_")
        return self.cache_dir / f"{sanitized}.json"

    def get(self, key: str) -> Optional[Any]:
        cache_path = self._get_cache_path(key)
        if not cache_path.exists():
            return None
        try:
            with open(cache_path, "r", encoding="utf-8") as f:
                data = json.load(f)
            cached_time = data.get("_cached_at", 0)
            if time.time() - cached_time > self.ttl:
                cache_path.unlink(missing_ok=True)
                return None
            return data.get("value")
        except (json.JSONDecodeError, OSError):
            return None

    def set(self, key: str, value: Any, ttl: Optional[int] = None) -> None:
        cache_path = self._get_cache_path(key)
        data = {"value": value, "_cached_at": time.time(), "_ttl": ttl or self.ttl}
        try:
            with open(cache_path, "w", encoding="utf-8") as f:
                json.dump(data, f)
        except OSError:
            pass

    def clear(self, key: Optional[str] = None) -> None:
        if key:
            self._get_cache_path(key).unlink(missing_ok=True)
        else:
            for cache_file in self.cache_dir.glob("*.json"):
                cache_file.unlink(missing_ok=True)

    def get_or_set(self, key: str, factory, ttl: Optional[int] = None) -> Any:
        cached = self.get(key)
        if cached is not None:
            return cached
        value = factory()
        self.set(key, value, ttl)
        return value
