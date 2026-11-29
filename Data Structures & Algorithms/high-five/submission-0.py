import heapq

class Solution:
    def highFive(self, items: List[List[int]]) -> List[List[int]]:
        students = set([item[0] for item in items])
        res = []
        for student in students:
            scores = [item[1] for item in items if item[0] == student]
            res.append([student, sum(heapq.nlargest(5, scores)) // 5])
        return res