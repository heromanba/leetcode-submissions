class Solution:
    def longestNiceSubarray(self, nums: list[int]) -> int:
        one_bit_idx = [None for _ in range(30)]
        res = 0
        start = 0
        for end in range(len(nums)):
            for i in range(30):
                bit = (nums[end] >> i)&1
                if bit == 1:
                    # check if any 1 at the same bit in the current window
                    if one_bit_idx[i] is not None:
                        if one_bit_idx[i] >= start:
                            start = one_bit_idx[i] + 1
                            # update stale idx that's not in the current window
                        else:
                            one_bit_idx[i] = None
                    # first 1 at bit i in the window
                    one_bit_idx[i] = end
            #print(start, end, one_bit_idx)
            res = max(res, end-start+1)
        return res


