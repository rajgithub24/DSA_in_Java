class Solution:
    def climbStairs(self, n: int) -> int:
        if n <=2:
            return n
        before, last = 1, 2
        for step in range(3, n+1):
            before, last = last, before + last
        return last