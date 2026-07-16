"""Fortune calculator that orchestrates fortune display."""

from datetime import date
from typing import Optional

from colorama import Fore, Style

from core.fortune.algorithms import FortuneAlgorithm
from core.fortune.advices import AdviceGenerator
from core.fortune.zodiak import ZodiakInfo
from utils.colors import ColorPrinter, colorize
from utils.icons import IconManager
from utils.i18n import t, get_i18n


FORTUNE_LEVEL_COLORS = {
    "GreatMisfortune": Fore.RED, "BadLuck": Fore.LIGHTRED_EX,
    "Misfortune": Fore.YELLOW, "Luck": Fore.GREEN,
    "GoodLuck": Fore.LIGHTGREEN_EX, "GreatLuck": Fore.LIGHTYELLOW_EX,
}


class FortuneCalculator:
    """Calculates and displays daily fortune information."""

    def __init__(self, config: Optional[dict] = None):
        self.config = config or {}
        self.algorithm = FortuneAlgorithm()
        self.advice_gen = AdviceGenerator(lang=get_i18n().lang)
        self.zodiak = ZodiakInfo()
        self.printer = ColorPrinter()
        self.icons = IconManager(
            self.config.get("today", {}).get("display", {}).get("show_icons", True)
        )
        fortune_config = self.config.get("today", {}).get("fortune", {})
        self.default_algorithm = fortune_config.get("algorithm", "classical")
        self.show_advice = fortune_config.get("show_advice", True)
        self.detail_level = fortune_config.get("detail_level", "normal")

    def calculate(self, year: Optional[int] = None, month: Optional[int] = None,
                  day: Optional[int] = None, algorithm: Optional[str] = None) -> dict:
        today = date.today()
        year = year or today.year
        month = month or today.month
        day = day or today.day
        algo = algorithm or self.default_algorithm
        level_name, level_value = self.algorithm.calculate(year, month, day, algo)
        western = self.zodiak.get_western_zodiac(month, day)
        chinese = self.zodiak.get_chinese_zodiac(year)
        advice = self.advice_gen.get_detailed_advice(level_name, self.detail_level)
        return {
            "level_name": level_name, "level_value": level_value,
            "algorithm": algo, "western_zodiac": western,
            "chinese_zodiac": chinese, "advice": advice,
            "date": f"{year}-{month:02d}-{day:02d}",
        }

    def display(self, year: Optional[int] = None, month: Optional[int] = None,
                day: Optional[int] = None, algorithm: Optional[str] = None) -> None:
        result = self.calculate(year, month, day, algorithm)
        i18n = get_i18n()
        icon = self.icons.fortune_icon(result["level_name"])
        color = FORTUNE_LEVEL_COLORS.get(result["level_name"], Fore.WHITE)
        level_display = i18n.t(result["level_name"])
        print(f"{color}{icon}{t('fortune')}: {level_display}{Style.RESET_ALL}")
        if result["western_zodiac"]:
            sign = result["western_zodiac"].get("sign", "")
            print(f"  {t('western_zodiac')}: {i18n.zodiac(sign)}")
        print(f"  {t('chinese_zodiac')}: {i18n.animal(result['chinese_zodiac'])}")
        algo_display = i18n.t(result["algorithm"])
        print(f"  {t('algorithm')}: {algo_display.capitalize()}")
        if result["advice"]:
            print(f"{Fore.CYAN}  {t('daily_advice')}:{Style.RESET_ALL}")
            for tip in result["advice"]:
                print(f"    · {tip}")
