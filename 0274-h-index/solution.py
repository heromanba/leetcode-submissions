class Solution:
    def hIndex(self, citations: list[int]) -> int:
        citations = sorted(citations)
        res = 0
        for i in range(len(citations)-1, -1, -1):
            if len(citations)-i <= citations[i]:
                res = max(res, len(citations)-i)
        return res
