class Solution:
    def circularPermutation(self, n: int, start: int) -> List[int]:
        ret = [0]
        idx = 0
        for i in range(n):
            for j in reversed(ret):
                target = j|1<<i
                if target == start:
                    idx = len(ret)
                ret.append(target)
        return ret[idx:]+ret[:idx]
