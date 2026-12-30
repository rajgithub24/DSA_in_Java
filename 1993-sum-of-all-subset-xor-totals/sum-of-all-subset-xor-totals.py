class Solution:
    def subsetXORSum(self, nums: list[int]) -> int:
        def solve(nums, index, XORsum):
            if index >= len(nums):
                return XORsum
            include = solve(nums, index+1, XORsum ^ nums[index])
            exclude = solve(nums, index+1, XORsum)
            return include + exclude
        return solve(nums, 0, 0)