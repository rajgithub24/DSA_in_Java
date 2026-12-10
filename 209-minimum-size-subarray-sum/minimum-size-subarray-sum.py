class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        if not nums:
            return 0        
        n = len(nums)
        min_len = float('inf')  
        left = 0
        current_sum = 0
        for right in range(n):
            current_sum += nums[right]
            
            while current_sum >= target:
                window_length = right - left + 1
                min_len = min(min_len, window_length)
                current_sum -= nums[left]
                left += 1
        return min_len if min_len != float('inf') else 0