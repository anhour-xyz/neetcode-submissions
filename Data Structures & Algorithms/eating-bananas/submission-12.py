class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        res = r
        while l <= r:
            mid = (l+r) // 2
            total = 0
            for p in piles:
                if p % mid:
                    total += p // mid + 1
                else:
                    total += p // mid
            if total <= h:
                res = min(res,mid)
                r = mid - 1
            else:
                l = mid + 1
        return res