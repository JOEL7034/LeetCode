class Solution:

    def coinChange(self, coins: list[int], amount: int) -> int:
        if amount == 0:
            return 0

        inf = amount + 1
        dp = [inf] * (amount + 1)
        dp[0] = 0

        for coin in coins:
            for x in range(coin, amount + 1):
                if dp[x - coin] + 1 < dp[x]:
                    dp[x] = dp[x - coin] + 1

        return dp[amount] if dp[amount] <= amount else -1