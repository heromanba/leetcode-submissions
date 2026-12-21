class Solution:
    def countPrimes(self, n: int) -> int:
        if n <= 2:
            return 0
        sieve = [0 for _ in range(n)]
        res = 0
        for i in range(2, n):
            if sieve[i] == 0:
                res += 1
                multiple = 2 * i
                while multiple < n:
                    sieve[multiple] = 1
                    multiple += i
        return res

