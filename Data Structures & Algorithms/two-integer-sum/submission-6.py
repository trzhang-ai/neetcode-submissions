class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashMap = {}
        for idx, num in enumerate(nums):
            hashMap[num] = idx
        for idx, num in enumerate(nums):
            if target - num in hashMap and idx != hashMap[target - num]:
                return [idx, hashMap[target - num]]

