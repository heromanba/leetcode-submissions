class Solution:
    def grayCode(self, n: int) -> list[int]:
        ret = []

        tot = 1 << n
        for i in range(tot):
            ret.append(i^(i>>1))
        
        return ret
