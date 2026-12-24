class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        res = []
        def backtrack(path):
            if len(path) == len(nums):
                res.append(path[:])
                return
            
            for i in nums:
                if i not in path:
                    path.append(i)
                    backtrack(path)
                    path.pop()
        backtrack([])
        return res