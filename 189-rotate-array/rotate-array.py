class Solution:
    def rotateArr(self, nums: list[int], l: int, r: int) -> None:
        while l < r:
            nums[l], nums[r] = nums[r], nums[l]
            l+= 1
            r-= 1
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        k = k%n
        self.rotateArr(nums, n-k, n-1)
        self.rotateArr(nums, 0, n-k-1)
        self.rotateArr(nums, 0, n-1)
        