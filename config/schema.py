"""Configuration schema definition and validation rules."""

from typing import Any, Dict, List, Optional

CONFIG_SCHEMA = {
    "today.display.font": {
        "type": str,
        "default": "tarty1",
        "description": "Font name for ASCII art rendering",
    },
    "today.display.color_theme": {
        "type": str,
        "default": "auto",
        "choices": ["auto", "dark", "light"],
        "description": "Color theme preference",
    },
    "today.display.show_icons": {
        "type": bool,
        "default": True,
        "description": "Show emoji icons in output",
    },
    "today.display.show_lunar": {
        "type": bool,
        "default": True,
        "description": "Display lunar calendar information",
    },
    "today.weather.enabled": {
        "type": bool,
        "default": True,
        "description": "Enable weather display",
    },
    "today.weather.default_city": {
        "type": str,
        "default": "Beijing",
        "description": "Default city for weather",
    },
    "today.weather.unit": {
        "type": str,
        "default": "celsius",
        "choices": ["celsius", "fahrenheit"],
        "description": "Temperature unit",
    },
    "today.weather.api_key": {
        "type": str,
        "default": "",
        "description": "Weather API key (optional)",
    },
    "today.fortune.algorithm": {
        "type": str,
        "default": "classical",
        "choices": ["classical", "modern", "zen"],
        "description": "Fortune calculation algorithm",
    },
    "today.fortune.show_advice": {
        "type": bool,
        "default": True,
        "description": "Show daily advice",
    },
    "today.fortune.detail_level": {
        "type": str,
        "default": "normal",
        "choices": ["minimal", "normal", "detailed"],
        "description": "Fortune detail level",
    },
    "today.calendar.week_start": {
        "type": str,
        "default": "monday",
        "choices": ["monday", "sunday"],
        "description": "First day of week",
    },
    "today.calendar.highlight_today": {
        "type": bool,
        "default": True,
        "description": "Highlight today's date",
    },
    "today.calendar.show_week_numbers": {
        "type": bool,
        "default": False,
        "description": "Display week numbers",
    },
    "today.ascii_art.gradient_enabled": {
        "type": bool,
        "default": True,
        "description": "Enable gradient colors in ASCII art",
    },
    "today.ascii_art.gradient_colors": {
        "type": list,
        "default": ["red", "yellow", "green", "cyan", "blue", "magenta"],
        "description": "Gradient color sequence",
    },
    "today.ascii_art.line_width": {
        "type": int,
        "default": 80,
        "description": "Maximum line width for ASCII art",
    },
}


def get_schema_for_key(key: str) -> Optional[Dict[str, Any]]:
    return CONFIG_SCHEMA.get(key)


def validate_schema_key(key: str, value: Any) -> bool:
    schema = get_schema_for_key(key)
    if schema is None:
        return True
    expected_type = schema["type"]
    if not isinstance(value, expected_type):
        return False
    choices = schema.get("choices")
    if choices is not None and value not in choices:
        return False
    return True


def get_known_keys() -> List[str]:
    return list(CONFIG_SCHEMA.keys())
