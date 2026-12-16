class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        res = 0
        for i in range(32):
            tmp = 0
            for n in nums:
                if n < 0:
                    n = n & (pow(2, 32)-1)
                tmp += (n >> i)&1
            tmp %= 3
            res |= (tmp<<i)
        # print(res)
        if res > pow(2, 31)-1:
            return res - pow(2, 32)
        else:
            return res
        
