from functools import cmp_to_key

def compare(a: str, b: str) -> int:
    if a + b > b + a:
        return -1  # 'a' comes first
    elif a + b < b + a:
        return 1   # 'b' comes first
    return 0
    
class Solution:
    def largestNumber(self, nums: list[int]) -> str:
        return ''.join(sorted([str(n) for n in nums], key=cmp_to_key(compare))).lstrip('0') or '0'
