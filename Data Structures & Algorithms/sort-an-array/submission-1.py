import random
class Solution:
    def partition(self,nums,l,r):
        i = random.randint(l,r)
        pivot = nums[i]
        nums[l], nums[i] = nums[i], nums[l]
        i, j = l + 1, r
        while True:
            while i <= j and nums[i] < pivot:
                i += 1
            while i <= j and nums[j] > pivot:
                j -= 1
            if i >= j: break
            nums[i], nums[j] = nums[j], nums[i]
            i += 1
            j -= 1
        nums[l], nums[j] = nums[j], nums[l]
        return j

    def sortArray(self, nums: List[int]) -> List[int]:
        def quick_sort(l,r):
            ordered = True
            for i in range(l,r):
                if nums[i] > nums[i+1]:
                    ordered = False
                    break
            if ordered: return
            i = self.partition(nums,l,r)
            quick_sort(l,i-1)
            quick_sort(i+1,r)
        

        quick_sort(0,len(nums)-1)
        return nums