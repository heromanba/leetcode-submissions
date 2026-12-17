class Solution:
    def maxProfit(self, k: int, prices: list[int]) -> int:
        if k >= len(prices) / 2:
            s0 = 0
            s1 = float('-inf')
            for p in prices:
                old_s0 = s0
                s0 = max(s0, s1+p)
                s1 = max(s1, old_s0-p)
            return s0
        dp = [
            [
                0, # hold cash
                float('-inf'), # hold stock
            ]
            for _ in range(k+1)
        ]
        for p in prices:
            for i in range(k, 0, -1):
                dp[i][0] = max(
                    dp[i][0], # continue to hold cash
                    dp[i][1] + p, # sell to hold cash
                )
                dp[i][1] = max(
                    dp[i][1], # continue to hold stock
                    dp[i-1][0] - p, # buy to hold stock
                )
        return dp[k][0]
