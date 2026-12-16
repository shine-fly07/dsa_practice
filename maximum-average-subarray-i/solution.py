class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        # Compute the sum of the first k elements
        window_sum = sum(nums[:k])
        max_sum = window_sum
        
        # Slide the window from index k to the end
        for i in range(k, len(nums)):
            window_sum += nums[i] - nums[i - k]
            if window_sum > max_sum:
                max_sum = window_sum
                
        return max_sum / k