class Solution:
    def fun(self, idx, nums, dp):
        if idx == 0:
            return nums[idx]
        if idx < 0:
            return 0
        if dp[idx] != -1:
            return dp[idx]
        pick = nums[idx] + self.fun(idx-2, nums, dp)
        not_pick = self.fun(idx-1, nums, dp)
        dp[idx] = max(pick, not_pick)
        return dp[idx] 
    def rob(self, nums: list[int]) -> int:
        n = len(nums)
        dp = [-1]*n
        return self.fun(n-1, nums, dp)