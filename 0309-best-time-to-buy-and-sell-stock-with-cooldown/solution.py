class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        # state for the T-2
        s00 = 0
        s01 = float('-inf')
        # state for the T-1
        s10 = 0
        s11 = float('-inf')
        for p in prices:
            old_s10 = s10
            old_s11 = s11
            s10 = max(
                s10, # continue to hold cash
                s11 + p, # sell stock to hold cash
            )
            s11 = max(
                s11, # continue to hold stock
                s00 - p, # buy to hold stock
            )
            s00 = old_s10
            s01 = old_s11
        return s10

            
