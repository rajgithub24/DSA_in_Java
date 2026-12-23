class Solution:
    def trailingZeroes(self, n: int) -> int:
        zeros = 0
        while n >= 5:
            n//= 5
            zeros+= n
        return zeros