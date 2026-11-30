class Solution:
    def successfulPairs(self, spells: List[int], potions: List[int], success: int) -> List[int]:
        res = []
        n = len(potions)
        potions.sort()
        for s in spells:
            l, r = 0, len(potions) - 1
            while l <= r:
                mid = (l+r) // 2
                if s * potions[mid] >= success:
                    r = mid - 1
                else:
                    l = mid + 1
            res.append(n-l)
        return res
