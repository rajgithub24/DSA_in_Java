class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        high = low = best = nums[0]
        for x in nums[1:]:
            cand = (x, high * x, low * x)
            high, low = max(cand), min(cand)
            best = max(best, high)
        return best