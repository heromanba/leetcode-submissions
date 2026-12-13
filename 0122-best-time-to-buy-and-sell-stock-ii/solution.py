class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        ret = 0
        stack = []
        for p in prices:
            if not stack or p >= stack[-1]:
                stack.append(p)
            else:
                if len(stack) <= 1:
                    while stack:
                        stack.pop()
                else:
                    max_p = stack.pop()
                    while stack:
                        min_p = stack.pop()
                    ret += (max_p-min_p)
                stack.append(p)
        if len(stack) >= 2:
            ret += (stack[-1]-stack[0])
        return ret

