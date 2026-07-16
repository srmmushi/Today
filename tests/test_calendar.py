"""Tests for calendar module components."""

import unittest
from datetime import date

from core.calendar.generator import CalendarGenerator
from core.calendar.formatter import CalendarFormatter
from core.calendar.lunar import LunarCalendar
from core.calendar.highlighter import DateHighlighter


class TestCalendarGenerator(unittest.TestCase):

    def setUp(self):
        self.generator = CalendarGenerator()

    def test_generate_weeks_january_2024(self):
        weeks = self.generator.generate_weeks(2024, 1, "monday")
        self.assertTrue(len(weeks) >= 4)
        self.assertTrue(len(weeks) <= 6)
        first_week = weeks[0]
        for day_num, month_num, year_num in first_week:
            if day_num != 0:
                self.assertEqual(month_num, 1)
                self.assertEqual(year_num, 2024)

    def test_generate_weeks_february_leap(self):
        weeks = self.generator.generate_weeks(2024, 2, "monday")
        all_days = [day for week in weeks for day, _, _ in week]
        self.assertIn(29, all_days)

    def test_generate_weeks_february_non_leap(self):
        weeks = self.generator.generate_weeks(2023, 2, "monday")
        all_days = [day for week in weeks for day, _, _ in week]
        self.assertIn(28, all_days)
        self.assertNotIn(29, all_days)

    def test_generate_weeks_sunday_start(self):
        weeks = self.generator.generate_weeks(2024, 1, "sunday")
        self.assertTrue(len(weeks) >= 4)

    def test_display_with_custom_year_month(self):
        try:
            self.generator.display(year=2024, month=6, show_lunar=False)
        except Exception as e:
            self.fail(f"display() raised {e}")


class TestCalendarFormatter(unittest.TestCase):

    def setUp(self):
        self.formatter = CalendarFormatter()

    def test_format_month_header(self):
        header = self.formatter.format_month_header(2024, 1)
        self.assertIn("2024", header)
        self.assertIn("January", header)

    def test_format_month_header_december(self):
        header = self.formatter.format_month_header(2024, 12)
        self.assertIn("December", header)

    def test_format_weekday_headers_default(self):
        headers = self.formatter.format_weekday_headers()
        self.assertIn("Mo", headers)
        self.assertIn("Su", headers)

    def test_format_weekday_headers_sunday_start(self):
        self.formatter.week_start = "sunday"
        headers = self.formatter.format_weekday_headers()
        self.assertIn("Su", headers)

    def test_format_week(self):
        week = [(1, 1, 2024), (2, 1, 2024), (3, 1, 2024)]
        formatted = self.formatter.format_week(week)
        self.assertIsInstance(formatted, str)

    def test_format_calendar_grid(self):
        weeks = [[(1, 1, 2024)]]
        grid = self.formatter.format_calendar_grid(2024, 1, weeks)
        self.assertIsInstance(grid, str)
        self.assertIn("2024", grid)


class TestLunarCalendar(unittest.TestCase):

    def setUp(self):
        self.lunar = LunarCalendar()

    def test_get_lunar_date_known_date(self):
        result = self.lunar.get_lunar_date(2024, 1, 1)
        self.assertIsNotNone(result)
        self.assertIn("year", result)
        self.assertIn("month", result)
        self.assertIn("day", result)

    def test_get_lunar_date_invalid(self):
        result = self.lunar.get_lunar_date(1900, 1, 1)
        self.assertIsNotNone(result)

    def test_get_year_name(self):
        name = self.lunar._get_year_name(2024)
        self.assertIsInstance(name, str)
        self.assertGreater(len(name), 0)

    def test_get_zodiac(self):
        zodiac = self.lunar._get_zodiac(2024)
        self.assertEqual(zodiac, "Dragon")


class TestDateHighlighter(unittest.TestCase):

    def setUp(self):
        self.highlighter = DateHighlighter()

    def test_is_today_today(self):
        today = date.today()
        self.assertTrue(self.highlighter.is_today(today.year, today.month, today.day))

    def test_is_today_not_today(self):
        self.assertFalse(self.highlighter.is_today(2020, 1, 1))

    def test_highlight_today(self):
        today = date.today()
        result = self.highlighter.highlight("15", today.year, today.month, today.day)
        self.assertNotEqual(result, "15")

    def test_highlight_not_today(self):
        result = self.highlighter.highlight("15", 2020, 1, 1)
        self.assertEqual(result, "15")

    def test_format_day_number(self):
        today = date.today()
        formatted = self.highlighter.format_day_number(15, today.year, today.month + 1 if today.month < 12 else 12)
        self.assertIsInstance(formatted, str)
        self.assertIn("15", formatted)


if __name__ == "__main__":
    unittest.main()
