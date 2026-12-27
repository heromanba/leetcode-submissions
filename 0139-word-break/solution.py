class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        dp = [False for _ in range(len(s)+1)]
        dp[0] = True
        for sub_len in range(1, len(s)+1):
            for word in wordDict:
                if len(word) <= sub_len and s[:sub_len].endswith(word):
                    dp[sub_len] = dp[sub_len] or dp[sub_len-len(word)]
        return dp[-1]
