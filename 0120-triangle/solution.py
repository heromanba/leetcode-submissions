class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        dp = [
            [None for _ in range(len(level))]
            for level in triangle
        ]
        def dfs(curr_level, curr_idx):
            if dp[curr_level][curr_idx] is not None:
                return dp[curr_level][curr_idx]
            if curr_level == len(triangle)-1:
                dp[curr_level][curr_idx] = triangle[curr_level][curr_idx]
                return triangle[curr_level][curr_idx]
            else:
                left = dfs(curr_level+1, curr_idx)
                right = dfs(curr_level+1, curr_idx+1)
                dp[curr_level][curr_idx] = min(left, right) + triangle[curr_level][curr_idx]
                # print(curr_level, curr_idx, dp[curr_level][curr_idx])
                return dp[curr_level][curr_idx]
        return dfs(0, 0)
