class Solution:
    def firstUniqChar(self, s: str) -> int:
        hashMap = {}
        for l in s:
            if l in hashMap:
                hashMap[l] += 1
            else:
                hashMap[l] = 1
        hashMap = {k: v for k, v in hashMap.items() if v == 1}
        res = list(hashMap)
        if res:
            return s.find(res[0])
        else:
            return -1
        