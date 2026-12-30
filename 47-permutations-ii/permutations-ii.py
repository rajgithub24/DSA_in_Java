class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        result = []
        def backtrack(start):
            if start == len(nums):
                result.append(nums[:])
                return
            unique = set()
            for i in range(start, len(nums)):
                if nums[i] in unique:
                    continue
                unique.add(nums[i])
                nums[start], nums[i] = nums[i], nums[start]
                backtrack(start + 1)
                nums[start], nums[i] = nums[i],  nums[start]
        backtrack(0)
        return result