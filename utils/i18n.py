"""Internationalization (i18n) support for EN and ZH."""

from typing import Dict, Optional

TRANSLATIONS: Dict[str, Dict[str, str]] = {
    "en": {
        "weather": "Weather",
        "condition": "Condition",
        "temperature": "Temperature",
        "feels_like": "feels like",
        "humidity": "Humidity",
        "pressure": "Pressure",
        "wind": "Wind",
        "visibility": "Visibility",
        "air_quality": "Air Quality",
        "warning": "Warning",
        "alerts": "Alerts",
        "forecast": "Forecast",
        "fortune": "Fortune",
        "western_zodiac": "Western Zodiac",
        "chinese_zodiac": "Chinese Zodiac",
        "algorithm": "Algorithm",
        "daily_advice": "Daily Advice",
        "calendar": "Calendar",
        "lunar": "Lunar",
        "time": "Time",
        "timezone": "Timezone",
        "local_time": "Local Time",
        "date": "Date",
        "region": "Region",
        "source": "Source",
        "no_data": "No data available",
        "today": "Today",
        "in": "in",
        "year": "Year",
        "of": "of",
        "good_morning": "Good morning",
        "good_afternoon": "Good afternoon",
        "good_evening": "Good evening",
        "air_excellent": "Excellent",
        "air_good": "Good",
        "air_moderate": "Moderate",
        "air_unhealthy": "Unhealthy",
        "air_hazardous": "Hazardous",
        "wind_unit": "km/h",
        "vis_unit": "km",
        "pressure_unit": "hPa",
        "activity": "Suggestion",
        "leap_month": "(Leap Month)",
        "GreatMisfortune": "GreatMisfortune",
        "BadLuck": "BadLuck",
        "Misfortune": "Misfortune",
        "Luck": "Luck",
        "GoodLuck": "GoodLuck",
        "GreatLuck": "GreatLuck",
        "classical": "Classical",
        "modern": "Modern",
        "traditional": "Traditional",
        "Unknown": "Unknown",
    },
    "zh": {
        "weather": "天气",
        "condition": "天气状况",
        "temperature": "温度",
        "feels_like": "体感温度",
        "humidity": "湿度",
        "pressure": "气压",
        "wind": "风力",
        "visibility": "能见度",
        "air_quality": "空气质量",
        "warning": "预警",
        "alerts": "天气预警",
        "forecast": "天气预报",
        "fortune": "今日运势",
        "western_zodiac": "西方星座",
        "chinese_zodiac": "生肖",
        "algorithm": "算法",
        "daily_advice": "每日建议",
        "calendar": "日历",
        "lunar": "农历",
        "time": "时间",
        "timezone": "时区",
        "local_time": "当地时间",
        "date": "日期",
        "region": "地区",
        "source": "来源",
        "no_data": "暂无数据",
        "today": "今天",
        "in": "在",
        "year": "年",
        "of": "",
        "good_morning": "早上好",
        "good_afternoon": "下午好",
        "good_evening": "晚上好",
        "air_excellent": "优",
        "air_good": "良",
        "air_moderate": "轻度污染",
        "air_unhealthy": "中度污染",
        "air_hazardous": "重度污染",
        "wind_unit": "公里/小时",
        "vis_unit": "公里",
        "pressure_unit": "百帕",
        "activity": "活动建议",
        "leap_month": "（闰月）",
        "GreatMisfortune": "大凶",
        "BadLuck": "凶",
        "Misfortune": "小凶",
        "Luck": "平",
        "GoodLuck": "吉",
        "GreatLuck": "大吉",
        "classical": "古典",
        "modern": "现代",
        "traditional": "传统",
        "Unknown": "未知",
        "January": "一月", "February": "二月", "March": "三月",
        "April": "四月", "May": "五月", "June": "六月",
        "July": "七月", "August": "八月", "September": "九月",
        "October": "十月", "November": "十一月", "December": "十二月",
        "Mo": "一", "Tu": "二", "We": "三", "Th": "四", "Fr": "五", "Sa": "六", "Su": "日",
        "Aries": "白羊座", "Taurus": "金牛座", "Gemini": "双子座",
        "Cancer": "巨蟹座", "Leo": "狮子座", "Virgo": "处女座",
        "Libra": "天秤座", "Scorpio": "天蝎座", "Sagittarius": "射手座",
        "Capricorn": "摩羯座", "Aquarius": "水瓶座", "Pisces": "双鱼座",
        "Rat": "鼠", "Ox": "牛", "Tiger": "虎", "Rabbit": "兔",
        "Dragon": "龙", "Snake": "蛇", "Horse": "马", "Goat": "羊",
        "Monkey": "猴", "Rooster": "鸡", "Dog": "狗", "Pig": "猪",
    },
}

ZODIAC_EN_TO_ZH = {
    "Aries": "白羊座", "Taurus": "金牛座", "Gemini": "双子座",
    "Cancer": "巨蟹座", "Leo": "狮子座", "Virgo": "处女座",
    "Libra": "天秤座", "Scorpio": "天蝎座", "Sagittarius": "射手座",
    "Capricorn": "摩羯座", "Aquarius": "水瓶座", "Pisces": "双鱼座",
}

ANIMAL_EN_TO_ZH = {
    "Rat": "鼠", "Ox": "牛", "Tiger": "虎", "Rabbit": "兔",
    "Dragon": "龙", "Snake": "蛇", "Horse": "马", "Goat": "羊",
    "Monkey": "猴", "Rooster": "鸡", "Dog": "狗", "Pig": "猪",
}


class I18n:
    """Internationalization helper."""

    def __init__(self, lang: str = "en"):
        self.lang = lang if lang in TRANSLATIONS else "en"

    def t(self, key: str) -> str:
        return TRANSLATIONS.get(self.lang, {}).get(key, TRANSLATIONS["en"].get(key, key))

    def zodiac(self, name: str) -> str:
        if self.lang == "zh":
            return ZODIAC_EN_TO_ZH.get(name, name)
        return name

    def animal(self, name: str) -> str:
        if self.lang == "zh":
            return ANIMAL_EN_TO_ZH.get(name, name)
        return name

    def set_lang(self, lang: str) -> None:
        if lang in TRANSLATIONS:
            self.lang = lang


_global_i18n = I18n()


def get_i18n() -> I18n:
    return _global_i18n


def set_i18n(lang: str) -> None:
    _global_i18n.set_lang(lang)


def t(key: str) -> str:
    return _global_i18n.t(key)
