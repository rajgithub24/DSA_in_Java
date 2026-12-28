class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        lis = {}
        def dfs(i, total):
            if i == len(nums):
                if total == target:
                    return 1
                return 0
            if (i, total) in lis:
                return lis[(i, total)]
            add = dfs(i+1, total + nums[i])
            subtract = dfs(i+1, total - nums[i])
            lis[(i, total)] = add + subtract
            return lis[(i, total)]
        return dfs(0, 0)