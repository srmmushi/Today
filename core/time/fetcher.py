"""World time fetcher using uapis.cn for China and worldtimeapi.org for international."""

import json
from datetime import datetime, timezone
from typing import Any, Dict, Optional

from core.weather.location import LocationDetector
from utils.colors import ColorPrinter

_TZ_CACHE: Optional[str] = None


def _get_system_tz() -> str:
    global _TZ_CACHE
    if _TZ_CACHE:
        return _TZ_CACHE
    try:
        now = datetime.now(timezone.utc).astimezone()
        offset = now.strftime("%z")
        if offset:
            name = f"UTC{offset[:3]}:{offset[3:]}"
            _TZ_CACHE = name
            return name
    except Exception:
        pass
    _TZ_CACHE = "Local"
    return "Local"


UAPIS_TIME_API = "https://uapis.cn/api/v1/misc/worldtime?city={city}"
WORLDTIME_API = "https://worldtimeapi.org/api/ip"


class TimeFetcher:
    """Fetches world time information with auto region detection."""

    def __init__(self, config: Optional[dict] = None):
        self.config = config or {}
        self.location = LocationDetector()
        self.printer = ColorPrinter()

    def fetch(self) -> Optional[Dict[str, Any]]:
        is_cn = self.location.is_china()
        if is_cn:
            city = self.location.get_city() or "北京"
            result = self._fetch_uapis(city)
            if result is not None:
                return result
            result = self._fetch_worldtime()
            if result is not None:
                return result
            return self._fallback_local()
        result = self._fetch_worldtime()
        if result is not None:
            return result
        return self._fallback_local()

    def _fetch_uapis(self, city: str) -> Optional[Dict[str, Any]]:
        try:
            import requests
            import urllib.parse
            response = requests.get(UAPIS_TIME_API.format(city=urllib.parse.quote(city)), timeout=10)
            if response.status_code == 200:
                raw = response.content
                try:
                    text = raw.decode("utf-8")
                except UnicodeDecodeError:
                    for enc in ["gbk", "gb2312", "gb18030"]:
                        try:
                            text = raw.decode(enc)
                            break
                        except UnicodeDecodeError:
                            continue
                    else:
                        text = raw.decode("utf-8", errors="replace")
                import json
                data = json.loads(text)
                return self._parse_uapis(data)
            return None
        except Exception:
            return None

    def _fetch_worldtime(self) -> Optional[Dict[str, Any]]:
        try:
            import requests
            response = requests.get(WORLDTIME_API, timeout=10)
            if response.status_code == 200:
                data = response.json()
                return self._parse_worldtime(data)
            return None
        except Exception:
            return None

    def _parse_uapis(self, data: dict) -> Dict[str, Any]:
        d = data.get("data", data)
        return {
            "timezone": d.get("timezone", d.get("time_zone", "")),
            "datetime": d.get("datetime", d.get("date_time", "")),
            "date": d.get("date", ""),
            "time": d.get("time", d.get("current_time", "")),
            "weekday": d.get("weekday", d.get("week", "")),
            "country": d.get("country", "CN"),
            "city": d.get("city", d.get("city_name", "")),
            "source": "uapis.cn",
        }

    def _fallback_local(self) -> Dict[str, Any]:
        now = datetime.now()
        tz_name = _get_system_tz()
        return {
            "timezone": tz_name,
            "datetime": now.isoformat(),
            "date": now.strftime("%Y-%m-%d"),
            "time": now.strftime("%H:%M:%S"),
            "weekday": now.strftime("%A"),
            "country": "",
            "city": self.location.get_city() or "",
            "source": "local",
        }

    def _parse_worldtime(self, data: dict) -> Dict[str, Any]:
        dt_str = data.get("datetime", "")
        return {
            "timezone": data.get("timezone", ""),
            "datetime": dt_str,
            "date": dt_str[:10] if dt_str else "",
            "time": dt_str[11:19] if len(dt_str) > 19 else (dt_str[11:16] if len(dt_str) > 16 else ""),
            "weekday": "",
            "country": "",
            "city": "",
            "source": "worldtimeapi.org",
            "utc_offset": data.get("utc_offset", ""),
            "day_of_year": data.get("day_of_year", ""),
            "week_number": data.get("week_number", ""),
        }

    def display(self) -> None:
        data = self.fetch()
        if data is None:
            self.printer.warning("Unable to fetch world time.")
            return

        from utils.colors import colorize
        print(f"{colorize('Time', 'cyan', bold=True)}:")
        print(f"  Timezone: {data.get('timezone', 'Unknown')}")
        if data.get("datetime"):
            print(f"  Local Time: {data['datetime']}")
        if data.get("date"):
            print(f"  Date: {data['date']}")
        if data.get("time"):
            print(f"  Time: {data['time']}")
        if data.get("city"):
            print(f"  Location: {data['city']}")
        print(f"  Source: {data.get('source', 'N/A')}")
