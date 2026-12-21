class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        # find next smaller height
        next_smaller = dict()
        stack = []
        for i, h in enumerate(heights):
            while stack and h < stack[-1][1]:
                idx, hh = stack.pop()
                next_smaller[idx] = i
            stack.append((i, h))
        while stack:
            idx, hh = stack.pop()
            next_smaller[idx] = len(heights)
        # find previous smaller height
        prev_smaller = dict()
        stack = []
        for i in range(len(heights)-1, -1, -1):
            h = heights[i]
            while stack and h < stack[-1][1]:
                idx, hh = stack.pop()
                prev_smaller[idx] = i
            stack.append((i, h))
        while stack:
            idx, hh = stack.pop()
            prev_smaller[idx] = -1
        # max area for each height when it's center
        res = float('-inf')
        for i, h in enumerate(heights):
            area = ((next_smaller[i]-1)-(prev_smaller[i]+1)+1)*h
            res = max(area, res)
        return res
