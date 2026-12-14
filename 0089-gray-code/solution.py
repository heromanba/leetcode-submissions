class Solution:
    def grayCode(self, n: int) -> list[int]:
        ret = [0]
        for i in range(n):
            for n in reversed(ret):
                ret.append(n | 1<<i)
        return ret
