class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        curMax = curMin = 1
        globMax = float('-inf')
        for n in nums:
            if n < 0:
                curMax, curMin = curMin, curMax
            curMax = max(curMax * n, n)
            curMin = min(curMin * n, n)
            globMax = max(globMax, curMax)
        return globMax