class Solution:
    def sumSubarrayMins(self, arr: list[int]) -> int:
        n = len(arr)
        prev = [-1]*n
        stack = []
        for i in range(n):
            while stack and arr[stack[-1]] >= arr[i]:
                stack.pop()
            if stack:
                prev[i] = stack[-1]
            else:
                prev[i] = -1
            stack.append(i)
        nxt = [len(arr)]*len(arr)
        stack = []
        for i in range(n-1, -1, -1):
            while stack and arr[stack[-1]] > arr[i]:
                stack.pop()
            if stack:
                nxt[i] = stack[-1]
            else:
                nxt[i] = n
            stack.append(i)
        total = 0
        for i in range(n):
            total+= arr[i]*(i - prev[i])*(nxt[i] - i)
        return total % (10**9 + 7)