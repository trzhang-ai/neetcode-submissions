import heapq

class Solution:
    def getFinalState(self, nums: List[int], k: int, multiplier: int) -> List[int]:
        i = 0
        while i < k:
            min_val, arg_min = min(nums), nums.index(min(nums))
            nums[arg_min] = min_val * multiplier
            i += 1
        return nums
        