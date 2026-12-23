import heapq
class Solution:
    def nthUglyNumber(self, n: int) -> int:
        heap = [1]
        on_heap = {1}
        i = 0
        while heap:
            top = heapq.heappop(heap)
            i += 1
            if i == n:
                return top
            on_heap.remove(top) 
            for p in [2,3,5]:
                if top*p not in on_heap:
                    heapq.heappush(heap, top*p)
                    on_heap.add(top*p)
            

