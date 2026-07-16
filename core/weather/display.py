"""Weather data display with icons, color coding, warnings, AQI, and activities."""

from typing import Any, Dict, Optional

from colorama import Fore, Style

from utils.colors import ColorPrinter, resolve_color
from utils.icons import IconManager
from utils.i18n import get_i18n, t
from utils.weather_activities import get_short_activity, get_air_quality_label, get_air_quality_advice


class WeatherDisplay:
    """Formats and displays weather data in terminal."""

    def __init__(self, show_icons: bool = True, unit: str = "celsius", lang: str = "",
                 color_config: Optional[Dict] = None):
        self.printer = ColorPrinter()
        self.icons = IconManager(show_icons)
        self.unit = unit
        self.lang = lang or get_i18n().lang
        self.color_config = color_config or {}

    def display(self, weather_data: Dict[str, Any]) -> None:
        if not weather_data:
            self.printer.warning(f"{t('weather')}: {t('no_data')}")
            return

        city = weather_data.get("city", t("unknown"))
        country = weather_data.get("country", "")
        condition = weather_data.get("condition", t("unknown"))
        description = weather_data.get("description", "")
        temp = weather_data.get("temperature")
        feels_like = weather_data.get("feels_like")
        humidity = weather_data.get("humidity")
        wind_speed = weather_data.get("wind_speed")
        wind_direction = weather_data.get("wind_direction")
        pressure = weather_data.get("pressure")
        visibility = weather_data.get("visibility")
        aqi = weather_data.get("aqi")
        alerts = weather_data.get("alerts")

        icon = self.icons.weather_icon(condition).strip()
        prefix = f"{icon}  " if icon else ""
        location_str = f"{city}, {country}" if country else city
        print(f"{Fore.CYAN}{prefix}{t('weather')} {t('in')} {location_str}{Style.RESET_ALL}")

        if condition:
            desc = condition
            if description and description.lower() != condition.lower():
                desc += f" ({description})"
            print(f"  {t('condition')}: {desc}")

        if temp is not None:
            temp_str = self._format_temp(temp)
            print(f"  {t('temperature')}: {temp_str}", end="")
            if feels_like is not None:
                print(f" ({t('feels_like')} {self._format_temp(feels_like)})", end="")
            print()

        if humidity is not None:
            print(f"  {t('humidity')}: {humidity}%")
        if wind_speed is not None:
            unit_label = t("wind_unit")
            wind_str = f"{wind_speed} {unit_label}"
            if wind_direction:
                wind_str += f" ({wind_direction})"
            print(f"  {t('wind')}: {wind_str}")
        if pressure is not None:
            print(f"  {t('pressure')}: {pressure} {t('pressure_unit')}")
        if visibility is not None:
            print(f"  {t('visibility')}: {visibility} {t('vis_unit')}")

        if aqi is not None:
            try:
                aqi_val = int(float(aqi))
            except (ValueError, TypeError):
                aqi_val = 0
            level = self._aqi_to_level(aqi_val)
            clang = get_i18n().lang
            label = get_air_quality_label(clang, level)
            advice = get_air_quality_advice(clang, level)
            print(f"  {t('air_quality')}: {label} (AQI: {aqi_val})")
            if advice:
                print(f"    {advice}")

        if alerts:
            self._display_alerts(alerts)

        current_lang = get_i18n().lang
        activity = get_short_activity(current_lang, condition)
        print(f"  {t('activity')}: {activity}")

    def _display_alerts(self, alerts) -> None:
        alert_color = resolve_color("alert", self.color_config)
        if isinstance(alerts, list):
            for alert in alerts:
                title = alert.get("title", alert.get("headline", alert.get("event", "")))
                level = alert.get("level", alert.get("severity", ""))
                content = alert.get("content", alert.get("description", alert.get("text", "")))
                parts = []
                if title:
                    parts.append(title)
                if level:
                    parts.append(f"[{level}]")
                if parts:
                    print(f"  {alert_color}{t('warning')}: {' '.join(parts)}{Style.RESET_ALL}")
                if content:
                    print(f"    {content}")
        elif isinstance(alerts, str):
            print(f"  {alert_color}{t('warning')}: {alerts}{Style.RESET_ALL}")

    def simple_display(self, weather_data: Dict[str, Any]) -> str:
        if not weather_data:
            return f"{t('weather')}: {t('no_data')}"
        condition = weather_data.get("condition", "?")
        temp = weather_data.get("temperature")
        city = weather_data.get("city", "?")
        icon = self.icons.weather_icon(condition)
        if temp is not None:
            return f"{icon}{city}: {condition}, {self._format_temp(temp)}"
        return f"{icon}{city}: {condition}"

    def _format_temp(self, temp: float) -> str:
        if self.unit == "celsius":
            return f"{temp:.1f}*C"
        else:
            return f"{temp * 9/5 + 32:.1f}*F"

    @staticmethod
    def _aqi_to_level(aqi: int) -> int:
        if aqi <= 50:
            return 1
        elif aqi <= 100:
            return 2
        elif aqi <= 150:
            return 3
        elif aqi <= 200:
            return 4
        elif aqi <= 300:
            return 5
        else:
            return 6

    def get_weather_color(self, condition: str) -> str:
        cl = condition.lower()
        if any(w in cl for w in ["sunny", "clear", "hot"]):
            return Fore.YELLOW
        if any(w in cl for w in ["cloud", "overcast", "fog", "mist"]):
            return Fore.LIGHTWHITE_EX
        if any(w in cl for w in ["rain", "drizzle", "shower"]):
            return Fore.CYAN
        if any(w in cl for w in ["snow", "sleet", "hail", "ice"]):
            return Fore.WHITE
        if any(w in cl for w in ["thunder", "storm", "lightning"]):
            return Fore.MAGENTA
        if any(w in cl for w in ["wind"]):
            return Fore.LIGHTCYAN_EX
        return Fore.WHITE
