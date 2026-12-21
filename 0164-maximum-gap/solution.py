class Solution:
    def maximumGap(self, nums: list[int]) -> int:
        if len(nums) < 2:
            return 0
        min_n = float('inf')
        max_n = float('-inf')
        for n in nums:
            min_n = min(min_n, n)
            max_n = max(max_n, n)
        avg_gap = math.ceil((max_n-min_n)/(len(nums)-1))
        if avg_gap <= 0:
            return 0
        n_buckets = (max_n-min_n)//avg_gap + 1
        buckets = [[float('inf'), float('-inf')] for _ in range(n_buckets)]
        for n in nums:
            bucket_id = (n-min_n) // avg_gap
            buckets[bucket_id][0] = min(buckets[bucket_id][0], n)
            buckets[bucket_id][1] = max(buckets[bucket_id][1], n)
        prev_max = None
        curr_min = None
        max_gap = float('-inf')
        for i, bucket in enumerate(buckets):
            if prev_max is None and bucket[1] != float('-inf'):
                prev_max = bucket[1]
                continue
            if bucket[0] != float('inf'):
                max_gap = max(max_gap, bucket[0]-prev_max)
                prev_max = bucket[1]
        return max_gap
            
                

