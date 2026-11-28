import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = list(map(lambda x: -x, stones))
        heapq.heapify(stones)
        while stones:
            try:
                big_stone = heapq.heappop(stones)
                small_stone = heapq.heappop(stones)
            except IndexError:
                return -big_stone
            smashed = big_stone - small_stone
            heapq.heappush(stones, smashed)
            print(stones)

        