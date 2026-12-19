class Solution:
    def reverseWords(self, s: str) -> str:
        return ' '.join([ss.strip() for ss in s.split(' ') if ss.strip()][::-1])
