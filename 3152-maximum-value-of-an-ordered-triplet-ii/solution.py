class Solution:
    def maximumTripletValue(self, nums: List[int]) -> int:
        prefix_max = [0 for _ in range(len(nums))]
        suffix_max = [0 for _ in range(len(nums))]
        for i in range(len(nums)):
            if i == 0:
                prefix_max[0] = nums[0]
            else:
                prefix_max[i] = max(prefix_max[i-1], nums[i])
        for i in range(len(nums)-1, -1, -1):
            if i == len(nums)-1:
                suffix_max[len(nums)-1] = nums[len(nums)-1]
            else:
                suffix_max[i] = max(suffix_max[i+1], nums[i])
        ret = 0
        for j in range(1, len(nums)-1):
            ret = max((prefix_max[j-1]-nums[j])*suffix_max[j+1], ret)
        return ret
