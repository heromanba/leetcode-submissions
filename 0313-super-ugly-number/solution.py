class Solution:
    def nthSuperUglyNumber(self, n: int, primes: list[int]) -> int:
        
        heap = [1]
        on_heap = {1}
        i = 0
        while heap:
            top = heapq.heappop(heap)
            i += 1
            # print(i, top)
            if i == n:
                return top
            on_heap.remove(top) 
            for p in primes:
                if top*p not in on_heap:
                    heapq.heappush(heap, top*p)
                    on_heap.add(top*p)
