class Solution:
    def specialArray(self, nums: List[int]) -> int:
        nums.sort()
        l, r = 0, max(nums)
        n = len(nums)
        while l <= r:
            mid = (l+r) // 2
            for i in range(n):
                if nums[i] >= mid:
                    break
            if n - i == mid: return mid
            elif n - i < mid:
                r = mid - 1
            else:
                l = mid + 1

        return -1