class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        maxi, right, left, zeros = 0, 0, 0, 0
        n = len(nums)
        while right< n:
            if nums[right] == 0:
                zeros += 1
            while zeros > k:
                if nums[left] == 0:
                    zeros-= 1
                left+= 1
            if zeros <= k:
                maxi = max(maxi, right - left + 1)
            right+= 1
        return maxi