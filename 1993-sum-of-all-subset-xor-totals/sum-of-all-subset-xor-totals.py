class Solution:
    def subsetXORSum(self, nums: list[int]) -> int:
        res = 0
        for n in nums:
            res = res | n
        return res * 2**(len(nums)-1)