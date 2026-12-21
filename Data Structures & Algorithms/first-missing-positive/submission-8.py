class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        n = len(nums)
        for i in range(len(nums)):
            while 0 <= nums[i] <= n and nums[i] != nums[nums[i]-1]:
                j = nums[i] - 1
                nums[j], nums[i] = nums[i], nums[j]

        for i, n in enumerate(nums):
            if n != i + 1: return i + 1
        return n + 1