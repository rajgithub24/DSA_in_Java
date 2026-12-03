class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        my_map = {}
        for num in nums:
            my_map[num] = my_map.get(num, 0) + 1
        for key in my_map:
            if my_map[key] == 1:
                return key
        