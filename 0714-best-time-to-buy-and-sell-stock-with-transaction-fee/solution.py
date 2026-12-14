class Solution:
    def maxProfit(self, prices: list[int], fee: int) -> int:
        cash = 0
        hold = -prices[0]
        for p in prices[1:]:
            cash = max(
                cash, # keep no trading
                hold+p-fee # sell holding
            )
            hold = max(
                hold, # keep holding stock
                cash-p, # buy stock
            )
        return cash
        


