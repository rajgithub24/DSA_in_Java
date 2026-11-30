class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        my_map = {}
        n = len(nums)
        for i in range(n):
            rem = target - nums[i]
            if rem in my_map:
                return [my_map[rem], i]
            my_map[nums[i]] = i
        