class Solution:
    def trap(self, height: list[int]) -> int:
        prefix = [0 for _ in range(len(height))]
        suffix = [0 for _ in range(len(height))]
        for i in range(len(height)):
            if i == 0:
                prefix[0] = height[0]
            else:
                prefix[i] = max(prefix[i-1], height[i])
        for i in range(len(height)-1, -1, -1):
            if i == len(height)-1:
                suffix[len(height)-1] = height[len(height)-1]
            else:
                suffix[i] = max(suffix[i+1], height[i])
        res = 0
        for i in range(1, len(height)-1):
            boundary = min(prefix[i-1], suffix[i+1])
            # print(i, prefix[i-1], suffix[i+1], height[i],boundary-height[i])
            if height[i] < boundary:
                res += (boundary-height[i])
        return res


