class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        res = 0
        for i in range(32):
            cnt = 0
            for n in nums:
                if n < 0:
                    n = pow(2, 32)+n
                cnt += ((n>>i)&1)
            cnt %= 3
            res += cnt<<i
        if res >= pow(2, 31):
            return res - pow(2, 32)
        else:
            return res
        
        
