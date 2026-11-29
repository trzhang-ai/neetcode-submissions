from collections import Counter, defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashMap = defaultdict(list)
        for s in strs:
            hashMap[frozenset(Counter(s).items())].append(s)
        return list(hashMap.values())
