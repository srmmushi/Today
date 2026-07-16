"""Fortune calculation algorithms with different methodologies."""

import math
from datetime import date
from typing import Callable, Dict, Tuple


FortuneResult = Tuple[str, int]
AlgorithmFn = Callable[[int, int, int], FortuneResult]

FORTUNE_LEVELS = [
    ("GreatMisfortune", 0), ("BadLuck", 1), ("Misfortune", 2),
    ("Luck", 3), ("GoodLuck", 4), ("GreatLuck", 5),
]


def _score_to_level(score: int) -> FortuneResult:
    if score > 90:
        return ("GreatLuck", 5)
    elif score > 75:
        return ("GoodLuck", 4)
    elif score > 55:
        return ("Luck", 3)
    elif score > 35:
        return ("Misfortune", 2)
    elif score > 15:
        return ("BadLuck", 1)
    else:
        return ("GreatMisfortune", 0)


class FortuneAlgorithm:
    """Registry and executor for fortune calculation algorithms."""

    def __init__(self):
        self.algorithms: Dict[str, AlgorithmFn] = {
            "classical": self.classical_chinese,
            "modern": self.modern_numerology,
            "zen": self.zen_calculation,
        }

    def calculate(self, year: int, month: int, day: int,
                  algorithm: str = "classical") -> FortuneResult:
        algo_fn = self.algorithms.get(algorithm, self.classical_chinese)
        try:
            return algo_fn(year, month, day)
        except Exception:
            return ("Luck", 3)

    def classical_chinese(self, year: int, month: int, day: int) -> FortuneResult:
        base = (year * 7 + month * 13 + day * 5) % 100
        lunar_factor = ((year % 12) * 3 + (month * 2) + day) % 10
        score = (base + lunar_factor * 5) % 100
        return _score_to_level(score)

    def modern_numerology(self, year: int, month: int, day: int) -> FortuneResult:
        life_path = sum(int(d) for d in str(year)) + month + day
        while life_path > 9:
            life_path = sum(int(d) for d in str(life_path))
        expression = (year * month * day) % 100
        synergy = (life_path * 7 + expression * 3) % 100
        return _score_to_level(synergy)

    def zen_calculation(self, year: int, month: int, day: int) -> FortuneResult:
        harmony = (year + month + day) % 100
        balance = (math.isqrt(year * month * day) * 3) % 100
        score = (harmony + balance) // 2
        return _score_to_level(score)

    def get_available_algorithms(self) -> list:
        return list(self.algorithms.keys())

    def register_algorithm(self, name: str, fn: AlgorithmFn) -> None:
        self.algorithms[name] = fn
