class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        LIMIT = 10**5
        max_abs1 = 0
        max_abs2 = 0

        for x in nums:
            ax = abs(x)
            if ax > max_abs1:
                max_abs2 = max_abs1
                max_abs1 = ax
            elif ax > max_abs2:
                max_abs2 = ax

        return max_abs1 * max_abs2 * LIMIT