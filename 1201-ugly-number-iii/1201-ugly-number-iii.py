import math


class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        lcm_ab = math.lcm(a, b)
        lcm_ac = math.lcm(a, c)
        lcm_bc = math.lcm(b, c)
        lcm_abc = math.lcm(a, b, c)

        def count_ugly_up_to(x: int) -> int:
            return (
                (x // a)
                + (x // b)
                + (x // c)
                - (x // lcm_ab)
                - (x // lcm_ac)
                - (x // lcm_bc)
                + (x // lcm_abc)
            )

        low, high = 1, n * min(a, b, c)
        while low < high:
            mid = low + (high - low) // 2
            if count_ugly_up_to(mid) >= n:
                high = mid
            else:
                low = mid + 1

        return low