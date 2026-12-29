class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        temp = []
        result = []
        def backtrack(start):
            if len(temp) == k:
                result.append(temp[:])
                return
            for i in range(start, n):
                temp.append(i+1)
                backtrack(i+1)
                temp.pop()
        backtrack(0)
        return result