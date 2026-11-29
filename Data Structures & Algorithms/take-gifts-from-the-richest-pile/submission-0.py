import math
import heapq

class Solution:
    def pickGifts(self, gifts: List[int], k: int) -> int:
        gifts = [-g for g in gifts]
        heapq.heapify(gifts)
        i = 0
        while i < k:
            max_gifts = -heapq.heappop(gifts)
            heapq.heappush(gifts, -math.floor(math.sqrt(max_gifts)))
            i += 1
        return -sum(gifts)
