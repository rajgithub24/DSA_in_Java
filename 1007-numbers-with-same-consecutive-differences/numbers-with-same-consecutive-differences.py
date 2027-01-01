class Solution:
    def numsSameConsecDiff(self, n: int, k: int) -> list[int]:
        result = []
        def backtrack(digit, last, l):
            if l == n:
                result.append(int(digit))
                return
            for i in range(10):
                if abs(last - i) == k:
                    backtrack(digit + str(i), i, l + 1)
        for i in range(1, 10):
            backtrack(str(i), i, 1)
        return result