class Solution:
    def rob(self, nums: list[int]) -> int:
        r00 = 0
        r01 = float('-inf')
        r10 = 0 # rob
        r11 = float('-inf') # do not rob
        for idx, n in enumerate(nums):
            old_r10 = r10
            old_r11 = r11
            r10 = max(
                r10, # no rob T-1 and T
                r11, # rob T-1 but no rob T
            )
            r11 = max(
                r00+n, # no rob T-2 but rob T
                r01+n, # rob T-2 but rob T
            )
            r00 = old_r10
            r01 = old_r11
        return max(r10, r11)

