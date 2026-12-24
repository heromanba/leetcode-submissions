class Solution:
    def hIndex(self, citations: list[int]) -> int:
        lo = 0
        hi = len(citations)
        res = 0
        while lo < hi:
            mid = (hi-lo)//2+lo
            h_idx = min(citations[mid], (len(citations)-mid))
            res = max(res, h_idx)
            if citations[mid] < (len(citations)-mid):
                lo = mid + 1
            else:
                hi = mid
        return res


