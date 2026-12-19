class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        curMax = nums[0]
        globMax = curMax
        for i in range(1,len(nums)):
            curMax = max(curMax + nums[i], nums[i])
            globMax = max(globMax,curMax)
        return globMax