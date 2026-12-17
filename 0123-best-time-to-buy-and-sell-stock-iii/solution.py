class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        dp = [
            [
                0, # hold cash
                float('-inf') # hold stock
            ] for _ in range(3)
        ]
        for p in prices:
            for i in range(2, 0, -1):
                # hold cash
                dp[i][0] = max(
                    dp[i][0], # continue to hold cash
                    dp[i][1] + p, # sell stock to hold cash
                )
                # hold stock
                dp[i][1] = max(
                    dp[i][1], # continue to hold stock
                    dp[i-1][0] - p, # buy stock increase transaction
                )
            # print(p, dp)
        return dp[2][0]


