class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        l, r = max(nums), sum(nums)
        res = r
        def check(target):
            subarray = 0
            total = 0
            for n in nums:
                if total + n < target:
                    total += n
                else:
                    if total + n == target:
                        total = 0
                    else:
                        total = n
                    subarray += 1
            if total: subarray += 1
            if subarray <= k: return True
            else: return False

        while l <= r:
            mid = (l+r) // 2
            if check(mid):
                r = mid - 1
                res = min(res,mid)
            else:
                l = mid + 1
        return res