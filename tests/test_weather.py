"""Tests for weather module components."""

import unittest

from core.weather.fetcher import WeatherFetcher
from core.weather.parser import WeatherParser
from core.weather.display import WeatherDisplay
from core.weather.location import LocationDetector


class TestWeatherFetcher(unittest.TestCase):

    def setUp(self):
        self.fetcher = WeatherFetcher()

    def test_init_default_city(self):
        self.assertIsNotNone(self.fetcher.default_city)

    def test_fetch_no_network(self):
        result = self.fetcher.fetch("NonexistentCityXYZ123")
        self.assertIsNone(result)

    def test_display_no_city(self):
        try:
            self.fetcher.display("NonexistentCityXYZ123")
        except Exception:
            pass

    def test_unit_default(self):
        self.assertEqual(self.fetcher.unit, "celsius")

    def test_parse_wttr_response_empty(self):
        result = self.fetcher._parse_wttr_response({})
        self.assertIsNone(result)


class TestWeatherParser(unittest.TestCase):

    def setUp(self):
        self.parser = WeatherParser()

    def test_parse_openweather_valid(self):
        data = {
            "main": {"temp": 22.5, "feels_like": 21.0, "temp_min": 18.0, "temp_max": 25.0, "humidity": 65, "pressure": 1013},
            "weather": [{"main": "Clear", "description": "clear sky", "icon": "01d"}],
            "wind": {"speed": 3.5, "deg": 180},
            "name": "Beijing", "sys": {"country": "CN"},
            "visibility": 10000, "clouds": {"all": 0},
        }
        result = self.parser.parse_openweather(data)
        self.assertIsNotNone(result)
        self.assertEqual(result["temperature"], 22.5)
        self.assertEqual(result["city"], "Beijing")
        self.assertEqual(result["condition"], "Clear")

    def test_parse_openweather_invalid(self):
        result = self.parser.parse_openweather({})
        self.assertIsNone(result)

    def test_parse_weatherapi_valid(self):
        data = {
            "current": {"temp_c": 25.0, "feelslike_c": 24.0, "humidity": 60, "pressure_mb": 1012,
                        "condition": {"text": "Sunny", "icon": "//cdn.weatherapi.com/ico"},
                        "wind_kph": 15, "wind_degree": 200, "vis_km": 10, "cloud": 5},
            "location": {"name": "Shanghai", "country": "China"},
        }
        result = self.parser.parse_weatherapi(data)
        self.assertIsNotNone(result)
        self.assertEqual(result["temperature"], 25.0)
        self.assertEqual(result["city"], "Shanghai")

    def test_auto_parse_openweather(self):
        data = {"weather": [{"main": "Clouds"}], "main": {"temp": 20}, "name": "Test"}
        result = self.parser.auto_parse(data)
        self.assertIsNotNone(result)


class TestWeatherDisplay(unittest.TestCase):

    def setUp(self):
        self.display = WeatherDisplay(show_icons=False)

    def test_display_with_data(self):
        data = {"city": "Beijing", "country": "CN", "condition": "Clear", "description": "clear sky",
                "temperature": 22.5, "feels_like": 21.0, "humidity": 65, "wind_speed": 3.5,
                "pressure": 1013, "visibility": 10}
        try:
            self.display.display(data)
        except Exception as e:
            self.fail(f"display() raised {e}")

    def test_display_empty_data(self):
        try:
            self.display.display({})
        except Exception as e:
            self.fail(f"display() raised {e}")

    def test_format_temp_celsius(self):
        formatted = self.display._format_temp(25.0)
        self.assertIn("*C", formatted)

    def test_format_temp_fahrenheit(self):
        self.display.unit = "fahrenheit"
        formatted = self.display._format_temp(25.0)
        self.assertIn("*F", formatted)

    def test_simple_display(self):
        data = {"city": "Beijing", "condition": "Clear", "temperature": 22.5}
        result = self.display.simple_display(data)
        self.assertIn("Beijing", result)

    def test_get_weather_color_sunny(self):
        color = self.display.get_weather_color("Sunny")
        self.assertIsNotNone(color)

    def test_get_weather_color_rain(self):
        color = self.display.get_weather_color("Rainy")
        self.assertIsNotNone(color)


class TestLocationDetector(unittest.TestCase):

    def setUp(self):
        self.detector = LocationDetector()

    def test_detect_no_network(self):
        result = self.detector.detect()
        self.assertIsNone(result)

    def test_get_city_no_network(self):
        city = self.detector.get_city()
        self.assertIsNone(city)

    def test_get_coordinates_no_network(self):
        coords = self.detector.get_coordinates()
        self.assertIsNone(coords)

    def test_get_public_ip_no_network(self):
        ip = self.detector.get_public_ip()
        self.assertIsNone(ip)


if __name__ == "__main__":
    unittest.main()
