"""Tests for fortune module components."""

import unittest

from core.fortune.calculator import FortuneCalculator
from core.fortune.algorithms import FortuneAlgorithm
from core.fortune.advices import AdviceGenerator
from core.fortune.zodiak import ZodiakInfo


class TestFortuneCalculator(unittest.TestCase):

    def setUp(self):
        self.calculator = FortuneCalculator()

    def test_calculate_default(self):
        result = self.calculator.calculate()
        self.assertIn("level_name", result)
        self.assertIn("level_value", result)
        self.assertIn("advice", result)

    def test_calculate_specific_date(self):
        result = self.calculator.calculate(2024, 6, 15)
        self.assertEqual(result["date"], "2024-06-15")

    def test_calculate_all_algorithms(self):
        for algo in ["classical", "modern", "zen"]:
            result = self.calculator.calculate(2024, 6, 15, algorithm=algo)
            self.assertIn(result["level_name"], [
                "GreatMisfortune", "BadLuck", "Misfortune", "Luck", "GoodLuck", "GreatLuck",
            ])
            self.assertIn(result["level_value"], range(6))

    def test_level_value_range(self):
        for year in [2020, 2021, 2022, 2023, 2024]:
            for month in [1, 6, 12]:
                for day in [1, 15, 28]:
                    result = self.calculator.calculate(year, month, day)
                    self.assertIn(result["level_value"], range(6))


class TestFortuneAlgorithm(unittest.TestCase):

    def setUp(self):
        self.algo = FortuneAlgorithm()

    def test_classical_chinese(self):
        level, value = self.algo.classical_chinese(2024, 6, 15)
        self.assertIn(level, ["GreatMisfortune", "BadLuck", "Misfortune", "Luck", "GoodLuck", "GreatLuck"])
        self.assertIn(value, range(6))

    def test_modern_numerology(self):
        level, value = self.algo.modern_numerology(2024, 6, 15)
        self.assertIn(level, ["GreatMisfortune", "BadLuck", "Misfortune", "Luck", "GoodLuck", "GreatLuck"])

    def test_zen_calculation(self):
        level, value = self.algo.zen_calculation(2024, 6, 15)
        self.assertIn(level, ["GreatMisfortune", "BadLuck", "Misfortune", "Luck", "GoodLuck", "GreatLuck"])

    def test_get_available_algorithms(self):
        algorithms = self.algo.get_available_algorithms()
        self.assertIn("classical", algorithms)
        self.assertIn("modern", algorithms)
        self.assertIn("zen", algorithms)

    def test_register_custom_algorithm(self):
        def custom(y, m, d):
            return ("GreatLuck", 5)
        self.algo.register_algorithm("test", custom)
        self.assertIn("test", self.algo.get_available_algorithms())
        result = self.algo.calculate(2024, 6, 15, "test")
        self.assertEqual(result[0], "GreatLuck")


class TestAdviceGenerator(unittest.TestCase):

    def setUp(self):
        self.advice = AdviceGenerator()

    def test_get_advice_great_luck(self):
        advice = self.advice.get_advice("GreatLuck", count=2)
        self.assertIsInstance(advice, list)
        self.assertLessEqual(len(advice), 2)

    def test_get_advice_great_misfortune(self):
        advice = self.advice.get_advice("GreatMisfortune", count=1)
        self.assertIsInstance(advice, list)
        self.assertGreaterEqual(len(advice), 1)

    def test_get_affirmation(self):
        affirmation = self.advice.get_affirmation()
        self.assertIsInstance(affirmation, str)
        self.assertGreater(len(affirmation), 0)

    def test_get_detailed_advice_minimal(self):
        advice = self.advice.get_detailed_advice("Luck", "minimal")
        self.assertLessEqual(len(advice), 1)

    def test_get_detailed_advice_detailed(self):
        advice = self.advice.get_detailed_advice("Luck", "detailed")
        self.assertGreater(len(advice), 0)

    def test_get_taboo_activities(self):
        taboos = self.advice.get_taboo_activities("GreatMisfortune")
        self.assertIsInstance(taboos, list)
        self.assertGreater(len(taboos), 0)

    def test_get_favorable_activities(self):
        favorable = self.advice.get_favorable_activities("GreatLuck")
        self.assertIsInstance(favorable, list)
        self.assertGreater(len(favorable), 0)


class TestZodiakInfo(unittest.TestCase):

    def setUp(self):
        self.zodiak = ZodiakInfo()

    def test_get_western_zodiac_aries(self):
        result = self.zodiak.get_western_zodiac(4, 1)
        self.assertEqual(result["sign"], "Aries")

    def test_get_western_zodiac_taurus(self):
        result = self.zodiak.get_western_zodiac(5, 1)
        self.assertEqual(result["sign"], "Taurus")

    def test_get_chinese_zodiac(self):
        self.assertEqual(self.zodiak.get_chinese_zodiac(2024), "Dragon")

    def test_get_chinese_zodiac_2023(self):
        self.assertEqual(self.zodiak.get_chinese_zodiac(2023), "Rabbit")

    def test_get_daily_zodiac_fortune(self):
        fortune = self.zodiak.get_daily_zodiac_fortune("Aries")
        self.assertIsInstance(fortune, str)
        self.assertGreater(len(fortune), 0)


if __name__ == "__main__":
    unittest.main()
