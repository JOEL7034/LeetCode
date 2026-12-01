from math import gcd


class Solution:
    def simplifiedFractions(self, n: int) -> list[str]:
        result: list[str] = []
        for d in range(2, n + 1):
            for x in range(1, d):
                if gcd(x, d) == 1:
                    result.append(f"{x}/{d}")
        return result