"""Tests for configuration module components."""

import unittest

from config.loader import ConfigLoader
from config.defaults import DEFAULT_CONFIG, DEFAULT_FONT
from config.schema import validate_schema_key, get_known_keys
from config.validator import ConfigValidator, flatten_config, deep_merge


class TestDefaults(unittest.TestCase):

    def test_default_font_is_tarty1(self):
        self.assertEqual(DEFAULT_FONT, "tarty1")

    def test_default_config_contains_font(self):
        self.assertEqual(DEFAULT_CONFIG["today"]["display"]["font"], "tarty1")

    def test_default_config_structure(self):
        self.assertIn("today", DEFAULT_CONFIG)
        self.assertIn("display", DEFAULT_CONFIG["today"])
        self.assertIn("weather", DEFAULT_CONFIG["today"])
        self.assertIn("fortune", DEFAULT_CONFIG["today"])
        self.assertIn("calendar", DEFAULT_CONFIG["today"])

    def test_default_weather_settings(self):
        weather = DEFAULT_CONFIG["today"]["weather"]
        self.assertEqual(weather["unit"], "celsius")
        self.assertEqual(weather["default_city"], "Beijing")


class TestConfigLoader(unittest.TestCase):

    def setUp(self):
        self.loader = ConfigLoader()

    def test_load_defaults(self):
        config = self.loader.load()
        self.assertEqual(config["today"]["display"]["font"], "tarty1")

    def test_get_existing_key(self):
        self.loader._cache = DEFAULT_CONFIG
        self.assertEqual(self.loader.get("today.display.font"), "tarty1")

    def test_get_nonexistent_key(self):
        self.loader._cache = DEFAULT_CONFIG
        self.assertEqual(self.loader.get("nonexistent.key", "fallback"), "fallback")

    def test_get_nested_nonexistent(self):
        self.loader._cache = DEFAULT_CONFIG
        self.assertIsNone(self.loader.get("today.display.nonexistent"))

    def test_reload(self):
        self.loader._cache = {"cached": True}
        config = self.loader.reload()
        self.assertNotEqual(config.get("cached"), True)


class TestSchema(unittest.TestCase):

    def test_validate_schema_key_valid(self):
        self.assertTrue(validate_schema_key("today.display.font", "big"))

    def test_validate_schema_key_invalid_type(self):
        self.assertFalse(validate_schema_key("today.display.font", 123))

    def test_validate_schema_key_with_choices(self):
        self.assertTrue(validate_schema_key("today.weather.unit", "celsius"))

    def test_validate_schema_key_invalid_choice(self):
        self.assertFalse(validate_schema_key("today.weather.unit", "kelvin"))

    def test_get_known_keys(self):
        keys = get_known_keys()
        self.assertIn("today.display.font", keys)
        self.assertIn("today.weather.unit", keys)


class TestConfigValidator(unittest.TestCase):

    def setUp(self):
        self.validator = ConfigValidator()

    def test_validate_valid_config(self):
        valid, errors, warnings = self.validator.validate(DEFAULT_CONFIG)
        self.assertTrue(valid)

    def test_validate_invalid_config(self):
        bad_config = {"today": {"display": {"font": 123}}}
        valid, errors, warnings = self.validator.validate(bad_config)
        self.assertFalse(valid)

    def test_merge_with_defaults(self):
        user = {"today": {"display": {"font": "big"}}}
        merged = self.validator.merge_with_defaults(user, DEFAULT_CONFIG)
        self.assertEqual(merged["today"]["display"]["font"], "big")
        self.assertEqual(merged["today"]["weather"]["unit"], "celsius")

    def test_deep_merge_partial_override(self):
        merged = deep_merge({"a": {"b": 1, "c": 2}}, {"a": {"b": 99}})
        self.assertEqual(merged["a"]["b"], 99)
        self.assertEqual(merged["a"]["c"], 2)

    def test_flatten_config(self):
        flat = flatten_config({"a": {"b": {"c": 1}}})
        self.assertEqual(flat, {"a.b.c": 1})


if __name__ == "__main__":
    unittest.main()
