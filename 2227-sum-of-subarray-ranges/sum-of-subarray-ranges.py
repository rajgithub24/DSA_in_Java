class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        nums.append(float("inf"))
        stack = []
        res = 0
        for i in range(len(nums)):
            while stack and nums[stack[-1]] < nums[i]:
                j = stack.pop()
                r = i-1
                l = stack[-1] + 1 if stack else 0
                res+= nums[j] * (r-j+1) * (j-l+1)
            stack.append(i)
        
        stack.clear()
        nums.pop()
        nums.append(float("-inf"))
        for i in range(len(nums)):
            while stack and nums[stack[-1]] > nums[i]:
                j = stack.pop()
                r = i-1
                l = stack[-1] + 1 if stack else 0
                res-= nums[j] * (r-j+1) * (j-l+1)
            stack.append(i)
        return res
