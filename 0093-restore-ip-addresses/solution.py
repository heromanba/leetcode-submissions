class Solution:
    def restoreIpAddresses(self, s: str) -> list[str]:
        res = []
        def backtrack(s, start, curr):
            if start == len(s):
                if len(curr) == 4:
                    res.append('.'.join(curr))
                return
            if curr and curr[-1] != '0' and 0 <= int(curr[-1]+s[start]) <= 255:
                # attach to last int
                old_curr = curr[-1]
                curr[-1] = old_curr+s[start]
                backtrack(s, start+1, curr)
                curr[-1] = old_curr
            if len(curr) <= 3:
                # create a new int
                curr.append(s[start])
                backtrack(s, start+1, curr)
                curr.pop()
        backtrack(s, 0, [])
        return res
