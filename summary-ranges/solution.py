class Solution:
    def summaryRanges(self, nums: list[int]) -> list[str]:
        ranges = []
        n = len(nums)
        if n == 0:
            return ranges
        
        start = nums[0]
        for i in range(n):
            # Check if we are at the end or the next number is not consecutive
            if i == n - 1 or nums[i] + 1 != nums[i + 1]:
                if start == nums[i]:
                    ranges.append(str(start))
                else:
                    ranges.append(f"{start}->{nums[i]}")
                
                if i + 1 < n:
                    start = nums[i + 1]
                    
        return ranges