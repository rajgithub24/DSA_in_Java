class Solution:
    def solve(self, idx, total, subset, nums, target, result):
        if total == target:
            result.append(subset.copy())
            return
        elif total > target:
            return
        if idx >= len(nums):
            return
        subset.append(nums[idx])
        sum = total + nums[idx]
        self.solve(idx, sum, subset, nums, target, result)
        sum = total
        subset.pop()
        self.solve(idx+1, sum, subset, nums, target, result)
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        result = []
        self.solve(0, 0, [], candidates, target, result)
        return result
        