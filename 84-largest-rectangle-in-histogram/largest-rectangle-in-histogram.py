class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        maxArea = 0
        stack = []
        for i, h in enumerate(heights+[0]):
            while stack and heights[stack[-1]] > h:
                H = heights[stack.pop()]
                if not stack:
                    W = i
                else:
                    W = i - stack[-1] -1
                maxArea = max(maxArea, W*H)
            stack.append(i)
        return maxArea