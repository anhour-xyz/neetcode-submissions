class Solution:
    def minimumDifference(self, nums: List[int], k: int) -> int:
        nums.sort()
        diff = float('inf')
        diff = min(diff, nums[k-1] - nums[0])
        for i in range(1,len(nums)-k+1):
            diff = min(diff, nums[i+k-1] - nums[i])
        return diff