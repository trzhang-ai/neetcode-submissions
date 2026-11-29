class Solution:
    def mySqrt(self, x: int) -> int:
        low, high = 0, x + 1
        while low < high:
            mid = (low + high) // 2
            if mid ** 2 > x:
                high = mid
            elif mid ** 2 < x:
                low += 1
            else:
                return mid
        return mid