class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        n = len(nums2)
        ans = {}
        stack = []
        for i in range(n-1, -1, -1):
            while stack and stack[-1] <= nums2[i]:
                stack.pop()
            if len(stack) == 0:
                ans[nums2[i]] = -1
            else:
                ans[nums2[i]] = stack[-1]
            stack.append(nums2[i])
        res = []
        for i in nums1:
            res.append(ans[i])
        return res