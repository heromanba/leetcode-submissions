class Solution:
    def singleNumber(self, nums: list[int]) -> list[int]:
        xors = 0
        for n in nums:
            xors ^= n
        set_bit = 0
        for i in range(32):
            if (xors>>i)&1 == 1:
                set_bit = i
        # 011
        # 101
        left = xors
        right = xors
        for n in nums:
            if (n>>set_bit)&1 == 1:
                left ^= n
            else:
                right ^= n
        return [left, right]
