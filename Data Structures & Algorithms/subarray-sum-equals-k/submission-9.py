class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        map = defaultdict(int)
        total = 0
        res = 0
        for n in nums:
            map[total] += 1
            total += n
            res += map[total-k]
        return res