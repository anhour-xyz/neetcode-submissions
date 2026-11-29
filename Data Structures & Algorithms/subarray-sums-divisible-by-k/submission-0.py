class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:
        res = 0
        total = 0
        cnt = defaultdict(int)
        for n in nums:
            cnt[total] += 1
            total = (total+n) % k
            res += cnt[total]
        return res

