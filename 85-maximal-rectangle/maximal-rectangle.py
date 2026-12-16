class Solution:
    def maximalRectangle(self, matrix: list[list[str]]) -> int:
        n = len(matrix)
        m = len(matrix[0])
        res = 0
        height = [0]*(m+1)
        for i in range(n):
            for j in range(m):
                if matrix[i][j] == "1":
                    height[j]+= 1
                else:
                    height[j] = 0
            stack = [0]
            for j in range(1, m+1):
                while stack and height[stack[-1]] >= height[j]:
                    h = height[stack.pop()]
                    w = j - 1 -(stack[-1] if stack else -1)
                    res = max(res, h*w)
                stack.append(j)
        return res