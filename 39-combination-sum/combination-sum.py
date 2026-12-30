class Solution:

    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        result = []
        def backtrack(idx, total, subset):
            if total == target:
                result.append(subset[:])
                return
            if idx >= len(candidates) or total > target:
                return
            subset.append(candidates[idx])
            sum = total + candidates[idx]
            backtrack(idx, sum, subset)
            sum = total
            subset.pop()
            backtrack(idx+1, sum, subset)
        backtrack(0, 0, [])
        return result
        