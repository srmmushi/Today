"""Lunar calendar conversion and display."""

from datetime import date
from typing import Optional

from utils.i18n import get_i18n

LUNAR_MONTH_NAMES = [
    "", "First Month", "Second Month", "Third Month",
    "Fourth Month", "Fifth Month", "Sixth Month",
    "Seventh Month", "Eighth Month", "Ninth Month",
    "Tenth Month", "Eleventh Month", "Twelfth Month",
]

LUNAR_MONTH_NAMES_ZH = [
    "", "正月", "二月", "三月",
    "四月", "五月", "六月",
    "七月", "八月", "九月",
    "十月", "十一月", "腊月",
]

LUNAR_DAY_NAMES = [
    "", "First Day", "Second Day", "Third Day",
    "Fourth Day", "Fifth Day", "Sixth Day",
    "Seventh Day", "Eighth Day", "Ninth Day",
    "Tenth Day", "Eleventh Day", "Twelfth Day",
    "Thirteenth Day", "Fourteenth Day", "Fifteenth Day",
    "Sixteenth Day", "Seventeenth Day", "Eighteenth Day",
    "Nineteenth Day", "Twentieth Day", "Twenty-first Day",
    "Twenty-second Day", "Twenty-third Day", "Twenty-fourth Day",
    "Twenty-fifth Day", "Twenty-sixth Day", "Twenty-seventh Day",
    "Twenty-eighth Day", "Twenty-ninth Day", "Thirtieth Day",
]

LUNAR_DAY_NAMES_ZH = [
    "", "初一", "初二", "初三",
    "初四", "初五", "初六", "初七", "初八", "初九", "初十",
    "十一", "十二", "十三", "十四", "十五",
    "十六", "十七", "十八", "十九", "二十",
    "廿一", "廿二", "廿三", "廿四", "廿五",
    "廿六", "廿七", "廿八", "廿九", "三十",
]

HEAVENLY_STEMS = ["Jia", "Yi", "Bing", "Ding", "Wu", "Ji", "Geng", "Xin", "Ren", "Gui"]
HEAVENLY_STEMS_ZH = ["甲", "乙", "丙", "丁", "戊", "己", "庚", "辛", "壬", "癸"]
EARTHLY_BRANCHES = ["Zi", "Chou", "Yin", "Mao", "Chen", "Si", "Wu", "Wei", "Shen", "You", "Xu", "Hai"]
EARTHLY_BRANCHES_ZH = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]
ZODIAC_SIGNS = ["Rat", "Ox", "Tiger", "Rabbit", "Dragon", "Snake", "Horse", "Goat", "Monkey", "Rooster", "Dog", "Pig"]
ZODIAC_SIGNS_ZH = ["鼠", "牛", "虎", "兔", "龙", "蛇", "马", "羊", "猴", "鸡", "狗", "猪"]


class LunarCalendar:
    """Provides lunar calendar date information."""

    def __init__(self):
        self._lunar_cache = {}

    def _use_zh(self) -> bool:
        return get_i18n().lang == "zh"

    def get_lunar_date(self, year: int, month: int, day: int) -> Optional[dict]:
        cache_key = f"{year}-{month}-{day}"
        if cache_key in self._lunar_cache:
            return self._lunar_cache[cache_key]

        try:
            import lunardate
            lunar = lunardate.LunarDate.fromSolarDate(year, month, day)
            result = {
                "year": lunar.year,
                "month": lunar.month,
                "day": lunar.day,
                "is_leap": lunar.isLeapMonth,
                "year_name": self._get_year_name(lunar.year),
                "month_name": self._get_month_name(lunar.month),
                "day_name": self._get_day_name(lunar.day),
                "zodiac": self._get_zodiac(lunar.year),
            }
            self._lunar_cache[cache_key] = result
            return result
        except ImportError:
            return self._calculate_approximate_lunar(year, month, day)
        except Exception:
            return self._calculate_approximate_lunar(year, month, day)

    def _calculate_approximate_lunar(self, year: int, month: int, day: int) -> dict:
        base_solar = date(1900, 1, 31)
        target = date(year, month, day)
        delta = (target - base_solar).days
        lunar_year = 1900
        lunar_month = 1
        lunar_day = 1 + delta
        while lunar_day > 30:
            lunar_day -= 30
            lunar_month += 1
            if lunar_month > 12:
                lunar_month = 1
                lunar_year += 1
        if lunar_day < 1:
            lunar_day = 1
        return {
            "year": lunar_year,
            "month": lunar_month,
            "day": max(1, min(30, lunar_day)),
            "is_leap": False,
            "year_name": self._get_year_name(lunar_year),
            "month_name": self._get_month_name(lunar_month),
            "day_name": self._get_day_name(max(1, min(30, lunar_day))),
            "zodiac": self._get_zodiac(lunar_year),
        }

    def _get_year_name(self, year: int) -> str:
        stem_index = (year - 4) % 10
        branch_index = (year - 4) % 12
        if self._use_zh():
            return f"{HEAVENLY_STEMS_ZH[stem_index]}{EARTHLY_BRANCHES_ZH[branch_index]}"
        return f"{HEAVENLY_STEMS[stem_index]}-{EARTHLY_BRANCHES[branch_index]}"

    def _get_month_name(self, month: int) -> str:
        if 1 <= month <= 12:
            if self._use_zh():
                return LUNAR_MONTH_NAMES_ZH[month]
            return LUNAR_MONTH_NAMES[month]
        return f"Month {month}" if not self._use_zh() else f"{month}月"

    def _get_day_name(self, day: int) -> str:
        if 1 <= day <= 30:
            if self._use_zh():
                return LUNAR_DAY_NAMES_ZH[day]
            return LUNAR_DAY_NAMES[day]
        return f"Day {day}" if not self._use_zh() else f"{day}日"

    def _get_zodiac(self, year: int) -> str:
        if self._use_zh():
            return ZODIAC_SIGNS_ZH[(year - 4) % 12]
        return ZODIAC_SIGNS[(year - 4) % 12]
