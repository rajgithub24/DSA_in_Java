class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        low = 0
        n = len(nums)
        high = n-1
        while low <= high:
            mid = low + (high - low)//2
            if target == nums[mid]:
                return mid
            elif nums[mid] < target:
                low = mid + 1
            else:
                high = mid - 1
        return low