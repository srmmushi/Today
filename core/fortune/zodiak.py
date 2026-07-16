"""Zodiac information for fortune display."""

from typing import Dict, List, Optional


WESTERN_ZODIAC = [
    ("Capricorn", (12, 22), (1, 19)),
    ("Aquarius", (1, 20), (2, 18)),
    ("Pisces", (2, 19), (3, 20)),
    ("Aries", (3, 21), (4, 19)),
    ("Taurus", (4, 20), (5, 20)),
    ("Gemini", (5, 21), (6, 20)),
    ("Cancer", (6, 21), (7, 22)),
    ("Leo", (7, 23), (8, 22)),
    ("Virgo", (8, 23), (9, 22)),
    ("Libra", (9, 23), (10, 22)),
    ("Scorpio", (10, 23), (11, 21)),
    ("Sagittarius", (11, 22), (12, 21)),
]

ZODIAK_TRAITS = {
    "Aries": {"element": "Fire", "symbol": "Ram", "lucky_num": 9, "color": "Red"},
    "Taurus": {"element": "Earth", "symbol": "Bull", "lucky_num": 6, "color": "Green"},
    "Gemini": {"element": "Air", "symbol": "Twins", "lucky_num": 5, "color": "Yellow"},
    "Cancer": {"element": "Water", "symbol": "Crab", "lucky_num": 2, "color": "White"},
    "Leo": {"element": "Fire", "symbol": "Lion", "lucky_num": 1, "color": "Gold"},
    "Virgo": {"element": "Earth", "symbol": "Maiden", "lucky_num": 5, "color": "Beige"},
    "Libra": {"element": "Air", "symbol": "Scales", "lucky_num": 6, "color": "Pink"},
    "Scorpio": {"element": "Water", "symbol": "Scorpion", "lucky_num": 8, "color": "Burgundy"},
    "Sagittarius": {"element": "Fire", "symbol": "Archer", "lucky_num": 3, "color": "Purple"},
    "Capricorn": {"element": "Earth", "symbol": "Goat", "lucky_num": 4, "color": "Brown"},
    "Aquarius": {"element": "Air", "symbol": "Water Bearer", "lucky_num": 7, "color": "Blue"},
    "Pisces": {"element": "Water", "symbol": "Fish", "lucky_num": 7, "color": "Sea Green"},
}


class ZodiakInfo:
    """Provides zodiac information for dates."""

    def get_western_zodiac(self, month: int, day: int) -> Optional[Dict]:
        for sign_name, start, end in WESTERN_ZODIAC:
            start_month, start_day = start
            end_month, end_day = end
            if (month == start_month and day >= start_day) or \
               (month == end_month and day <= end_day):
                traits = ZODIAK_TRAITS.get(sign_name, {})
                return {"sign": sign_name, "traits": traits}
        return {"sign": "Unknown", "traits": {}}

    def get_chinese_zodiac(self, year: int) -> str:
        animals = ["Rat", "Ox", "Tiger", "Rabbit", "Dragon", "Snake",
                    "Horse", "Goat", "Monkey", "Rooster", "Dog", "Pig"]
        return animals[(year - 4) % 12]

    def get_daily_zodiac_fortune(self, sign: str) -> str:
        fortunes = {
            "Aries": "Channel your energy into creative pursuits today.",
            "Taurus": "Patience will lead to unexpected rewards.",
            "Gemini": "Communication brings new opportunities.",
            "Cancer": "Trust your intuition in matters of the heart.",
            "Leo": "Your confidence inspires those around you.",
            "Virgo": "Pay attention to the small details.",
            "Libra": "Balance is key to harmony today.",
            "Scorpio": "Transformation is on the horizon.",
            "Sagittarius": "Adventure calls - answer it boldly.",
            "Capricorn": "Steady progress leads to lasting success.",
            "Aquarius": "Your unique perspective is your strength.",
            "Pisces": "Creativity flows through you today.",
        }
        return fortunes.get(sign, "A positive day awaits you.")
