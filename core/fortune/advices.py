"""Daily advice generation with bilingual (EN/ZH) support."""

import random
from typing import Dict, List, Optional

from utils.i18n import get_i18n


ADVICE_BY_LEVEL: Dict[str, Dict[str, List[str]]] = {
    "GreatMisfortune": {
        "en": [
            "Avoid major decisions today", "Stay home if possible, rest and recharge",
            "Double-check all important documents", "Avoid confrontations and arguments",
            "Take extra care with finances",
        ],
        "zh": [
            "今日不宜做重大决定", "尽量待在家中休息调整",
            "仔细检查所有重要文件", "避免与人发生冲突",
            "财务方面要格外小心",
        ],
    },
    "BadLuck": {
        "en": [
            "Proceed with caution in new endeavors", "Postpone important meetings if possible",
            "Focus on routine tasks rather than innovation", "Keep a low profile today",
            "Review plans carefully before acting",
        ],
        "zh": [
            "新项目需谨慎推进", "如有可能推迟重要会议",
            "专注于日常事务而非创新", "今天保持低调",
            "行动前仔细审视计划",
        ],
    },
    "Misfortune": {
        "en": [
            "Take calculated risks, but stay alert", "Moderate success through careful planning",
            "Listen to advice from trusted friends", "Balance optimism with realism",
            "Small steps lead to steady progress",
        ],
        "zh": [
            "可以承担计算过的风险，但要保持警惕", "谨慎规划可获适度成功",
            "多听朋友的建议", "在乐观与现实之间找到平衡",
            "小步快跑，稳步前进",
        ],
    },
    "Luck": {
        "en": [
            "Good day for starting new projects", "Social connections will prove valuable",
            "Your efforts will be recognized", "Consider learning something new",
            "Share your ideas with others",
        ],
        "zh": [
            "适合启动新项目的一天", "社交关系将带来价值",
            "你的努力会得到认可", "考虑学习新东西",
            "与他人分享你的想法",
        ],
    },
    "GoodLuck": {
        "en": [
            "Excellent day for important decisions", "Your creativity is at its peak - use it",
            "New opportunities are heading your way", "Collaboration will bring great results",
            "Trust your instincts today",
        ],
        "zh": [
            "做重大决定的绝佳日子", "创造力处于巅峰——好好利用",
            "新的机遇正向你走来", "合作将带来丰硕成果",
            "今天要相信你的直觉",
        ],
    },
    "GreatLuck": {
        "en": [
            "Outstanding day for bold moves", "Success is almost guaranteed",
            "Perfect timing for career moves", "Celebrate your achievements",
            "Share your good fortune with others",
        ],
        "zh": [
            "大胆行动的大好日子", "成功几乎唾手可得",
            "事业发展的完美时机", "庆祝你的成就吧",
            "与他人分享你的好运",
        ],
    },
}

DAILY_AFFIRMATIONS: Dict[str, List[str]] = {
    "en": [
        "Today is full of possibilities.", "You have the power to create change.",
        "Every moment is a fresh beginning.", "Your potential is limitless.",
        "Embrace the journey ahead.", "Kindness costs nothing but means everything.",
        "Stay curious about the world around you.", "Your attitude determines your direction.",
        "Small wins add up to big victories.", "Be the reason someone smiles today.",
        "You are stronger than you think.", "Every step forward counts.",
        "Believe in yourself and all that you are.", "Today is your day to shine.",
        "The best time to start is now.", "You make a difference just by being you.",
    ],
    "zh": [
        "今天充满无限可能。", "你有能力创造改变。",
        "每一个瞬间都是新的开始。", "你的潜力是无限的。",
        "拥抱前方的旅程。", "善良不费分文却意义非凡。",
        "对周围的世界保持好奇。", "你的态度决定你的方向。",
        "小小的胜利汇聚成大大的成就。", "成为今天让别人微笑的理由。",
        "你比自己想象的要坚强。", "每一步都算数。",
        "相信自己的一切。", "今天是你闪耀的日子。",
        "最好的开始时间就是现在。", "你的存在本身就是一种美好。",
    ],
}

TABOO_ACTIVITIES: Dict[str, Dict[str, List[str]]] = {
    "GreatMisfortune": {
        "en": ["Investing money", "Signing contracts", "Traveling long distance", "Starting new relationships"],
        "zh": ["投资理财", "签署合同", "长途旅行", "开始新恋情"],
    },
    "BadLuck": {
        "en": ["Making large purchases", "Changing jobs", "Borrowing or lending money"],
        "zh": ["大额消费", "换工作", "借钱或贷款"],
    },
    "Misfortune": {
        "en": ["Taking unnecessary risks", "Overcommitting to plans"],
        "zh": ["冒不必要的风险", "过度承诺"],
    },
}

FAVORABLE_ACTIVITIES: Dict[str, Dict[str, List[str]]] = {
    "GreatLuck": {
        "en": ["Start a business", "Propose marriage", "Invest in new opportunities", "Make major life changes"],
        "zh": ["创业", "求婚", "投资新机遇", "做出重大人生改变"],
    },
    "GoodLuck": {
        "en": ["Network with colleagues", "Start a creative project", "Plan for the future"],
        "zh": ["与同事交流", "启动创意项目", "规划未来"],
    },
    "Luck": {
        "en": ["Learn a new skill", "Connect with friends", "Organize your workspace"],
        "zh": ["学习新技能", "联系朋友", "整理工作空间"],
    },
}


class AdviceGenerator:
    """Generates daily advice with language support."""

    def __init__(self, show_advice: bool = True, lang: str = ""):
        self.show_advice = show_advice
        self._used_advice: set = set()
        self._lang_cache = lang or get_i18n().lang

    def _lang(self) -> str:
        return get_i18n().lang if not self._lang_cache else self._lang_cache

    def get_advice(self, fortune_level: str, count: int = 2) -> List[str]:
        if not self.show_advice:
            return []
        lang = self._lang()
        level_data = ADVICE_BY_LEVEL.get(fortune_level, ADVICE_BY_LEVEL["Luck"])
        advice_pool = level_data.get(lang, level_data.get("en", []))
        available = [a for a in advice_pool if a not in self._used_advice]
        if len(available) < count:
            self._used_advice.clear()
            available = advice_pool
        selected = random.sample(available, min(count, len(available)))
        self._used_advice.update(selected)
        return selected

    def get_affirmation(self) -> str:
        lang = self._lang()
        pool = DAILY_AFFIRMATIONS.get(lang, DAILY_AFFIRMATIONS["en"])
        return random.choice(pool)

    def get_detailed_advice(self, fortune_level: str, detail_level: str = "normal") -> List[str]:
        base_advice = self.get_advice(fortune_level)
        if detail_level == "minimal":
            return base_advice[:1]
        elif detail_level == "detailed":
            return base_advice + [self.get_affirmation()]
        return base_advice

    def get_taboo_activities(self, fortune_level: str) -> List[str]:
        lang = self._lang()
        data = TABOO_ACTIVITIES.get(fortune_level, {})
        return data.get(lang, data.get("en", []))

    def get_favorable_activities(self, fortune_level: str) -> List[str]:
        lang = self._lang()
        data = FAVORABLE_ACTIVITIES.get(fortune_level, {})
        return data.get(lang, data.get("en", []))
