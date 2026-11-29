import random
class Solution:
    def partition(self,nums,l,r):
        i = random.randint(l,r)
        pivot = nums[i]
        nums[i], nums[l] = nums[l], nums[i]
        i, j = l + 1, r
        while True:
            while i <= j and nums[i] < pivot:
                i += 1
            while i <= j and nums[j] > pivot:
                j -= 1
            if i >= j:
                break
            nums[i], nums[j] = nums[j], nums[i]
            i += 1
            j -= 1

        nums[l], nums[j] = nums[j], nums[l]
        return j


    def findKthLargest(self, nums: List[int], k: int) -> int:
        n = len(nums)
        target = n - k
        l, r = 0, n - 1
        while True:
            i = self.partition(nums,l,r)
            if i == target:
                return nums[i]
            elif i > target:
                r = i - 1
            else:
                l = i + 1