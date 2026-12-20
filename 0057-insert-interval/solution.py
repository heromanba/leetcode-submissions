class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        if not intervals:
            return [newInterval]
        res = []
        merged = False
        for interval in intervals:
            if not merged:
                if interval[0] <= newInterval[0] <= interval[1]:
                    merged = True
                    res.append([interval[0], max(interval[1], newInterval[1])]) 
                elif interval[0] <= newInterval[1] <= interval[1]:
                    merged = True
                    res.append([min(interval[0], newInterval[0]), interval[1]])
                elif newInterval[0] <= interval[0] and newInterval[1] >= interval[1]:
                    merged = True
                    res.append(newInterval)
                elif newInterval[1] < interval[0]:
                    merged = True
                    res.append(newInterval)
                    res.append(interval)
                else:
                    # no need to merge
                    res.append(interval)
            else:
                if res[-1][0] <= interval[0] <= res[-1][1]:
                    res[-1][1] = max(res[-1][1], interval[1])
                else:
                    res.append(interval)
        
        if not merged:
            res.append(newInterval)
        return res
