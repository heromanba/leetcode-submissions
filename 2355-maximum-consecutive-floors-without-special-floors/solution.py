class Solution:
    def maxConsecutive(self, bottom: int, top: int, special: list[int]) -> int:
        n = len(special)+2
        is_bottom_special = False
        is_top_special = False
        for i in special:
            if i == bottom:
                is_bottom_special = True
                n -= 1
            if i == top:
                is_top_special = True
                n -= 1
        if n-1==0:
            return 0
        avg_size = math.ceil((top-bottom)/(n-1))
        n_buckets = (top-bottom)//avg_size + 1
        
        buckets = [ [float('inf'), float('-inf')] for _ in range(n_buckets) ]
        buckets[0] = [bottom, bottom]
        buckets[-1] = [top, top]

        for s in special:
            bucket_id = (s-bottom)//avg_size
            buckets[bucket_id][0] = min(buckets[bucket_id][0], s)
            buckets[bucket_id][1] = max(buckets[bucket_id][1], s)
        
        prev_max = None
        res = float('-inf')
        for bucket in buckets:
            if prev_max is None and bucket[1] != float('-inf'):
                prev_max = bucket[1]
                continue
            if bucket[0] != float('inf'):
                diff = bucket[0] - prev_max + 1
                if prev_max != bottom or \
                    (prev_max == bottom and is_bottom_special):
                    diff -= 1
                if bucket[0] != top or \
                    (bucket[0] == top and is_top_special):
                    diff -= 1
                res = max(res, diff)
                prev_max = bucket[1]
        return res
                

