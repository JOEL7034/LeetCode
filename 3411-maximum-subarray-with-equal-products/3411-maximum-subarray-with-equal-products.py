import math


class Solution:
    def maxLength(self, nums: list[int]) -> int:
        n = len(nums)
        best = 0
        max_prod_bound = math.lcm(*nums) * max(nums)

        for start in range(n):
            prod = 1
            cur_gcd = 0
            cur_lcm = 1

            for end in range(start, n):
                val = nums[end]
                prod *= val
                cur_gcd = math.gcd(cur_gcd, val)
                cur_lcm = math.lcm(cur_lcm, val)

                if prod == cur_lcm * cur_gcd:
                    best = max(best, end - start + 1)

                if prod > max_prod_bound:
                    break

        return best