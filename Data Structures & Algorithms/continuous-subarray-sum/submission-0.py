class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        map = {}
        total = 0
        for i, n in enumerate(nums):
            if total not in map:
                map[total] = i 
            total = (total+n) % k
            if total in map and i - map[total] + 1 >= 2: return True
        return False