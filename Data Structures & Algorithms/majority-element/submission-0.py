class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        n = len(nums)
        hashMap = {}
        for num in nums:
            if num in hashMap:
                hashMap[num] += 1
            else:
                hashMap[num] = 1
        return [k for k, v in hashMap.items() if v > n / 2][0]