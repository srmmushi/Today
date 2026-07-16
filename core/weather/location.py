"""Location detection with disk cache."""

import json
import os
from pathlib import Path
from typing import Dict, Optional, Tuple


CACHE_FILE = Path.home() / ".today" / "location.json"


class LocationDetector:
    def __init__(self):
        self._cache = self._load_cache()

    def _load_cache(self):
        try:
            if CACHE_FILE.exists():
                return json.loads(CACHE_FILE.read_text())
        except Exception:
            pass
        return None

    def _save_cache(self, data):
        try:
            CACHE_FILE.parent.mkdir(parents=True, exist_ok=True)
            CACHE_FILE.write_text(json.dumps(data))
        except Exception:
            pass

    def detect(self) -> Optional[Dict[str, str]]:
        if self._cache is not None:
            return self._cache
        for url in [
            "https://ipinfo.io/json",
            "https://ipapi.co/json/",
        ]:
            try:
                import requests
                resp = requests.get(url, timeout=3)
                if resp.status_code != 200:
                    continue
                data = resp.json()
                loc = data.get("loc", "").split(",")
                result = {
                    "city": data.get("city", ""),
                    "region": data.get("region", ""),
                    "country": data.get("country", ""),
                    "latitude": loc[0] if len(loc) > 0 else "",
                    "longitude": loc[1] if len(loc) > 1 else "",
                }
                self._cache = result
                self._save_cache(result)
                return result
            except Exception:
                continue
        return None

    def get_city(self) -> Optional[str]:
        loc = self.detect()
        return loc.get("city") if loc else None

    def get_coordinates(self) -> Optional[Tuple[str, str]]:
        loc = self.detect()
        if loc and loc.get("latitude") and loc.get("longitude"):
            return (loc["latitude"], loc["longitude"])
        return None

    def is_china(self) -> bool:
        loc = self.detect()
        if loc is None:
            return False
        return loc.get("country", "") in ("CN", "China", "cn")
