"""Weather data parsing from various API sources."""

from typing import Any, Dict, Optional


def _to_float(val) -> Optional[float]:
    if val is None:
        return None
    try:
        return float(val)
    except (ValueError, TypeError):
        return None


class WeatherParser:
    """Parses weather data from different API response formats."""

    def parse_openweather(self, data: dict) -> Optional[Dict[str, Any]]:
        try:
            main = data.get("main", {})
            weather_list = data.get("weather", [{}])
            weather = weather_list[0] if weather_list else {}
            wind = data.get("wind", {})
            sys_info = data.get("sys", {})
            return {
                "temperature": main.get("temp"), "feels_like": main.get("feels_like"),
                "temp_min": main.get("temp_min"), "temp_max": main.get("temp_max"),
                "humidity": main.get("humidity"), "pressure": main.get("pressure"),
                "condition": weather.get("main", "Unknown"), "description": weather.get("description", ""),
                "icon": weather.get("icon", ""), "wind_speed": wind.get("speed"),
                "wind_deg": wind.get("deg"), "city": data.get("name", "Unknown"),
                "country": sys_info.get("country", ""), "visibility": data.get("visibility"),
                "clouds": data.get("clouds", {}).get("all", 0),
            }
        except (KeyError, IndexError, TypeError):
            return None

    def parse_weatherapi(self, data: dict) -> Optional[Dict[str, Any]]:
        try:
            current = data.get("current", {})
            location = data.get("location", {})
            condition = current.get("condition", {})
            return {
                "temperature": current.get("temp_c"), "feels_like": current.get("feelslike_c"),
                "temp_min": None, "temp_max": None,
                "humidity": current.get("humidity"), "pressure": current.get("pressure_mb"),
                "condition": condition.get("text", "Unknown"), "description": condition.get("text", ""),
                "icon": condition.get("icon", ""), "wind_speed": current.get("wind_kph"),
                "wind_deg": current.get("wind_degree"), "city": location.get("name", "Unknown"),
                "country": location.get("country", ""), "visibility": current.get("vis_km"),
                "clouds": current.get("cloud", 0),
            }
        except (KeyError, TypeError):
            return None

    def parse_generic(self, data: dict) -> Optional[Dict[str, Any]]:
        fields = {
            "temperature": ["temp", "temperature", "temp_c", "t"],
            "humidity": ["humidity", "hum", "h"],
            "pressure": ["pressure", "press", "p"],
            "wind_speed": ["wind_speed", "windspeed", "wind_kph", "speed"],
            "condition": ["condition", "weather", "main", "text", "description"],
        }
        result = {}
        for key, candidates in fields.items():
            for c in candidates:
                if c in data:
                    result[key] = data[c]
                    break
        result["city"] = data.get("name", data.get("city", "Unknown"))
        return result if result else None

    def parse_open_meteo(self, data: dict) -> Optional[Dict[str, Any]]:
        try:
            current = data.get("current_weather", {})
            hourly = data.get("hourly", {})
            daily = data.get("daily", {})
            return {
                "temperature": current.get("temperature"),
                "feels_like": None,
                "temp_min": daily.get("temperature_min", [None])[0] if daily.get("temperature_min") else None,
                "temp_max": daily.get("temperature_max", [None])[0] if daily.get("temperature_max") else None,
                "humidity": hourly.get("relative_humidity_2m", [None])[0] if hourly.get("relative_humidity_2m") else None,
                "pressure": None,
                "condition": self._wmo_code_to_condition(current.get("weathercode", 0)),
                "description": self._wmo_code_to_condition(current.get("weathercode", 0)),
                "icon": str(current.get("weathercode", 0)),
                "wind_speed": current.get("windspeed"),
                "wind_deg": current.get("winddirection"),
                "city": data.get("city", "Unknown"),
                "country": data.get("country", ""),
                "visibility": None,
                "clouds": None,
            }
        except (KeyError, TypeError):
            return None

    def parse_uapis(self, data: dict) -> Optional[Dict[str, Any]]:
        try:
            d = data.get("data", data)
            if "data" in data and isinstance(data["data"], dict):
                d = data["data"]
            alerts = data.get("alerts", data.get("warning", []))
            if isinstance(alerts, dict):
                alerts = [alerts]
            aqi_raw = d.get("aqi", d.get("air", d.get("air_quality")))
            if aqi_raw is None:
                aqi = None
            elif isinstance(aqi_raw, dict):
                aqi = aqi_raw.get("value", aqi_raw.get("aqi", aqi_raw.get("index")))
            else:
                aqi = aqi_raw
            result = {
                "temperature": _to_float(d.get("temp", d.get("temperature", d.get("wendu")))),
                "feels_like": _to_float(d.get("feels_like", d.get("feelstemp"))),
                "temp_min": _to_float(d.get("temp_min", d.get("mintemp"))),
                "temp_max": _to_float(d.get("temp_max", d.get("maxtemp"))),
                "humidity": _to_float(d.get("humidity", d.get("shidu"))),
                "pressure": _to_float(d.get("pressure", d.get("qiya"))),
                "condition": d.get("weather", d.get("condition", d.get("tianqi", "Unknown"))),
                "description": d.get("weather_desc", d.get("description", d.get("tianqi", ""))),
                "icon": d.get("icon", d.get("weather_icon", "")),
                "wind_speed": _to_float(d.get("wind_speed", d.get("windspeed", d.get("fengli")))),
                "wind_deg": _to_float(d.get("wind_deg", d.get("winddeg"))),
                "wind_direction": d.get("wind_direction", d.get("fengxiang", "")),
                "city": d.get("city", d.get("city_name", d.get("cityname", "Unknown"))),
                "country": d.get("country", "CN"),
                "visibility": _to_float(d.get("visibility", d.get("nengjiandu"))),
                "clouds": _to_float(d.get("cloud", d.get("clouds", d.get("yunliang")))),
                "aqi": aqi,
                "alerts": alerts if alerts else None,
            }
            return result
        except (KeyError, TypeError):
            return None

    @staticmethod
    def _wmo_code_to_condition(code: int) -> str:
        mapping = {
            0: "Clear", 1: "Mostly Clear", 2: "Partly Cloudy", 3: "Overcast",
            45: "Foggy", 48: "Depositing Rime Fog",
            51: "Light Drizzle", 53: "Moderate Drizzle", 55: "Dense Drizzle",
            56: "Light Freezing Drizzle", 57: "Dense Freezing Drizzle",
            61: "Slight Rain", 63: "Moderate Rain", 65: "Heavy Rain",
            66: "Light Freezing Rain", 67: "Heavy Freezing Rain",
            71: "Slight Snow", 73: "Moderate Snow", 75: "Heavy Snow",
            77: "Snow Grains",
            80: "Slight Rain Showers", 81: "Moderate Rain Showers", 82: "Violent Rain Showers",
            85: "Slight Snow Showers", 86: "Heavy Snow Showers",
            95: "Thunderstorm", 96: "Thunderstorm with Slight Hail", 99: "Thunderstorm with Heavy Hail",
        }
        return mapping.get(code, "Unknown")

    def auto_parse(self, data: dict) -> Optional[Dict[str, Any]]:
        if "current_weather" in data:
            return self.parse_open_meteo(data)
        if "weather" in data and isinstance(data["weather"], list):
            return self.parse_openweather(data)
        elif "current" in data and "location" in data:
            return self.parse_weatherapi(data)
        return self.parse_generic(data)
