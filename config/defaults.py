"""Default configuration values for Today CLI."""

DEFAULT_FONT = "tarty1"

DEFAULT_CONFIG = {
    "today": {
        "display": {
            "ascii_font": DEFAULT_FONT,
            "color_theme": "auto",
            "show_icons": True,
            "icon_style": "default",
            "show_lunar": True,
            "order": "ascii,calendar,fortune,weather",
            "time_enabled": False,
            "border_style": "none",
            "width": 0,
            "align": "left",
        },
        "weather": {
            "enabled": True,
            "default_city": "Beijing",
            "unit": "celsius",
            "api_key": "",
            "source": "auto",
            "forecast_days": 1,
            "wind_unit": "kmh",
            "show_pressure": True,
            "show_humidity": True,
            "show_wind": True,
            "show_visibility": True,
        },
        "fortune": {
            "algorithm": "classical",
            "show_advice": True,
            "detail_level": "normal",
            "show_zodiac": True,
            "zodiac_type": "both",
            "show_affirmation": False,
        },
        "calendar": {
            "week_start": "monday",
            "highlight_today": True,
            "show_week_numbers": False,
            "calendar_style": "default",
            "show_lunar": True,
            "lunar_format": "full",
        },
        "ascii_art": {
            "gradient_enabled": True,
            "gradient_mode": "char",
            "gradient_theme": "warm_cool",
            "gradient_colors": ["red", "yellow", "green", "cyan", "blue", "magenta"],
            "line_width": 80,
        },
        "language": {
            "locale": "en",
            "timezone": "auto",
            "lang": "en",
        },
        "output": {
            "color": True,
            "emoji": True,
            "verbose": False,
            "debug": False,
            "cache_ttl": 1800,
            "use_cache": True,
        },
        "colors": {
            "alert": "red",
            "warning": "yellow",
            "info": "cyan",
            "success": "green",
            "header": "white",
        },
    }
}
