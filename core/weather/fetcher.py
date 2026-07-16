"""Weather fetcher with simple cache and shared session."""

import json
import time
from datetime import datetime
from typing import Any, Dict, Optional

import requests

from core.weather.location import LocationDetector
from core.weather.parser import WeatherParser
from core.weather.display import WeatherDisplay
from utils.colors import ColorPrinter
from utils.i18n import get_i18n, t

OPEN_METEO_API = "https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true&hourly=relative_humidity_2m&daily=temperature_min,temperature_max&timezone=auto"
UAPIS_CN_API = "https://uapis.cn/api/v1/misc/weather?city={city}"
WTTR_API = "https://wttr.in/{city}?format=j1"

_cache: Dict[str, tuple] = {}
CACHE_TTL = 300


class WeatherFetcher:
    def __init__(self, config: Optional[dict] = None):
        self.config = config or {}
        self.location = LocationDetector()
        self.parser = WeatherParser()
        self.printer = ColorPrinter()
        self._session = requests.Session()

        wc = self.config.get("today", {}).get("weather", {})
        dc = self.config.get("today", {}).get("display", {})
        color_config = self.config.get("today", {}).get("colors", {})

        self.default_city = wc.get("default_city", "Beijing")
        self.api_key = wc.get("api_key", "")
        self.unit = wc.get("unit", "celsius")
        self.source = wc.get("source", "auto")
        self.lang = get_i18n().lang

        self.display = WeatherDisplay(
            show_icons=dc.get("show_icons", True), unit=self.unit, lang=self.lang,
            color_config=color_config,
        )

    def _get(self, url: str, **kw) -> Optional[requests.Response]:
        try:
            resp = self._session.get(url, timeout=5, **kw)
            return resp if resp.status_code == 200 else None
        except Exception:
            return None

    def _cached_fetch(self, key: str, fetcher) -> Optional[Dict[str, Any]]:
        now = time.time()
        if key in _cache and now - _cache[key][0] < CACHE_TTL:
            return _cache[key][1]
        result = fetcher()
        if result:
            _cache[key] = (now, result)
        return result

    def fetch(self, city: Optional[str] = None) -> Optional[Dict[str, Any]]:
        target = city or self.default_city or self.location.get_city() or "Beijing"

        if self.api_key:
            return self._fetch_openweather(target)

        if self.source == "open_meteo":
            return self._fetch_open_meteo(target)
        if self.source == "uapis":
            return self._fetch_uapis(target)
        if self.source == "wttr":
            return self._fetch_wttr(target)

        is_cn = self.location.is_china()
        if is_cn:
            return self._cached_fetch(f"uapis:{target}", lambda: self._fetch_uapis(target)) \
                or self._fetch_wttr(target)
        else:
            coords = self.location.get_coordinates()
            if coords:
                return self._cached_fetch(f"om:{coords}", lambda: self._fetch_open_meteo(target, coords)) \
                    or self._fetch_wttr(target)
            return self._fetch_wttr(target)

    def _fetch_open_meteo(self, city: str, coords: Optional[tuple] = None) -> Optional[Dict[str, Any]]:
        if not coords:
            loc = self.location.detect()
            if not loc or not loc.get("latitude"):
                return None
            coords = (loc["latitude"], loc["longitude"])
        resp = self._get(OPEN_METEO_API.format(lat=coords[0], lon=coords[1]))
        if not resp:
            return None
        data = resp.json()
        data["city"] = city
        return self.parser.parse_open_meteo(data)

    def _fetch_uapis(self, city: str) -> Optional[Dict[str, Any]]:
        resp = self._get(UAPIS_CN_API.format(city=city))
        if not resp:
            return None
        raw = resp.content
        for enc in ["utf-8", "gbk", "gb2312", "gb18030"]:
            try:
                text = raw.decode(enc)
                break
            except UnicodeDecodeError:
                continue
        else:
            text = raw.decode("utf-8", errors="replace")
        return self.parser.parse_uapis(json.loads(text))

    def _fetch_wttr(self, city: str) -> Optional[Dict[str, Any]]:
        resp = self._get(WTTR_API.format(city=city))
        if not resp:
            return None
        parsed = self.parser.auto_parse(resp.json()) or self._parse_wttr(resp.json())
        return parsed

    def _fetch_openweather(self, city: str) -> Optional[Dict[str, Any]]:
        params = {"q": city, "appid": self.api_key, "units": "metric"}
        resp = self._get("https://api.openweathermap.org/data/2.5/weather", params=params)
        return self.parser.parse_openweather(resp.json()) if resp else None

    def _parse_wttr(self, data: dict) -> Optional[Dict[str, Any]]:
        try:
            c = data.get("current_condition", [{}])[0]
            a = data.get("nearest_area", [{}])[0]
            return {
                "temperature": float(c.get("temp_C", 0)),
                "feels_like": float(c.get("FeelsLikeC", c.get("temp_C", 0))),
                "humidity": int(c.get("humidity", 0)),
                "pressure": int(c.get("pressure", 0)),
                "condition": c.get("weatherDesc", [{}])[0].get("value", "Unknown"),
                "wind_speed": float(c.get("windspeedKmph", 0)),
                "wind_deg": int(c.get("winddirDegree", 0)),
                "city": a.get("areaName", [{}])[0].get("value", "Unknown"),
                "country": a.get("country", [{}])[0].get("value", ""),
                "visibility": int(c.get("visibility", 0)),
                "clouds": int(c.get("cloudcover", 0)),
            }
        except (KeyError, IndexError, ValueError):
            return None

    def _add_time_data(self, data: Dict[str, Any]) -> Dict[str, Any]:
        now = datetime.now()
        data["current_time"] = now.strftime("%H:%M:%S")
        data["current_date"] = now.strftime("%Y-%m-%d")
        data["current_timezone"] = t("timezone")
        data["region"] = data.get("city", self.default_city)
        return data

    def show(self, city: Optional[str] = None) -> None:
        data = self.fetch(city)
        if data:
            data = self._add_time_data(data)
        self.display.display(data)
