class Solution:
    def solve(self, idx, subset, candidates, target, result):
        if target == 0:
            result.append(subset.copy())
            return
        for i in range(idx, len(candidates)):
            if i > idx and candidates[i] == candidates[i-1]:
                continue
            if candidates[i] > target:
                break
            subset.append(candidates[i])
            self.solve(i + 1, subset, candidates, target - candidates[i], result)
            subset.pop()
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        result = []
        self.solve(0, [], candidates, target, result)
        return result