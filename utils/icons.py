"""Icon and emoji management for display enrichment."""

from typing import Dict, Optional


class IconManager:
    """Manages icons and emojis used throughout the application."""

    def __init__(self, show_icons: bool = True, icon_style: str = "default"):
        self.show_icons = show_icons
        self.icon_style = icon_style
        self._cache: Dict[str, str] = {}

    def get(self, key: str) -> str:
        if not self.show_icons or self.icon_style == "none":
            return ""
        if key not in self._cache:
            self._cache[key] = ALL_ICONS.get(key, "")
        icon = self._cache[key]
        return f"{icon} " if icon else ""

    def weather_icon(self, condition: str) -> str:
        if not self.show_icons or self.icon_style == "none":
            return ""
        cl = condition.lower()
        for keyword, icon in WEATHER_ICONS.items():
            if keyword in cl:
                return f"{icon} "
        return "🌡 " if self.show_icons else ""

    def fortune_icon(self, level: str) -> str:
        if not self.show_icons or self.icon_style == "none":
            return ""
        icon = FORTUNE_ICONS.get(level, "")
        return f"{icon} " if icon else ""

    def calendar_icon(self, key: str) -> str:
        if not self.show_icons or self.icon_style == "none":
            return ""
        icon = CALENDAR_ICONS.get(key, "")
        return f"{icon} " if icon else ""


WEATHER_ICONS = {
    "sunny": "☀", "clear": "☀", "cloudy": "☁", "overcast": "☁",
    "partly cloudy": "⛅", "rainy": "🌧", "rain": "🌧", "drizzle": "🌦",
    "heavy rain": "🌊", "snowy": "❄", "snow": "❄", "sleet": "🌨",
    "stormy": "⛈", "thunder": "⛈", "foggy": "🌫", "fog": "🌫",
    "mist": "🌫", "windy": "💨", "wind": "💨", "hail": "🌨",
    "hot": "🥵", "cold": "🥶", "humid": "💧",
}

FORTUNE_ICONS = {
    "GreatMisfortune": "💀", "BadLuck": "😨", "Misfortune": "😟",
    "Luck": "😊", "GoodLuck": "🎉", "GreatLuck": "🌟",
}

CALENDAR_ICONS = {
    "today": "📅", "calendar": "🗓", "lunar": "🌙", "week": "📆", "event": "📌",
}

TIME_ICONS = {
    "alarm_clock": "🕐", "clock": "🕐", "time": "🕐",
}

ALL_ICONS = {**WEATHER_ICONS, **FORTUNE_ICONS, **CALENDAR_ICONS, **TIME_ICONS}
