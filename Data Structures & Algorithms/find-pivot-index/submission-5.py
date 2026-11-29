class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        pre = 0
        prefix = []
        for n in nums:
            prefix.append(pre)
            pre += n

        post = 0
        res = -1
        for i in range(len(nums)-1,-1,-1):
            if post == prefix[i]:
                res = i
            post += nums[i]
        return res