class Solution:
    def numDecodings(self, s: str) -> int:
        if s.startswith('0'):
            return 0
        mapping = { str(idx+1): c for idx, c in enumerate('ABCDEFGHIJKLMNOPQRSTUVWXYZ') }
        dp = [0 for _ in range(len(s)+1)]
        dp[-1]=1
        for i in range(len(s)):
            if i == 0:
                if s[0] in mapping:
                    dp[0] = 1
            else:
                # only check current letter
                if s[i] in mapping:
                    dp[i] += dp[i-1]
                # check current and previous letter
                if s[i-1:i+1] in mapping:
                    dp[i] += dp[i-2]
        return dp[-2]
