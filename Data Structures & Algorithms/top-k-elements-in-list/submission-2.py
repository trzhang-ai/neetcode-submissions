class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashMap = {}
        for num in nums:
            if num not in hashMap:
                hashMap[num] = 1
            else:
                hashMap[num] += 1
        top_k = list(sorted(hashMap.items(), key=lambda kv: kv[1], reverse=True))[:k]
        return [i[0] for i in top_k]