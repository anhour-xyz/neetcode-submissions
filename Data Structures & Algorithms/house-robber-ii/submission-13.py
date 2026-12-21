class Solution:
    def find(self, nums: List[int]) -> int:
        rob1, rob2 = 0, 0
        for n in nums:
            rob1, rob2 = rob2, max(rob1+n,rob2)
        return rob2
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1: return nums[0]
        return max(self.find(nums[1:]), self.find(nums[:-1]))
        