class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        map = defaultdict(int)
        total = 0
        res = 0
        for i in range(k):
            total += nums[i]
            map[nums[i]] += 1
        if len(map) == k: res = max(res,total)

        for i in range(1,len(nums)-k+1):
            total -= nums[i-1]
            map[nums[i-1]] -= 1
            if map[nums[i-1]] == 0: del map[nums[i-1]]
            total += nums[i+k-1]
            map[nums[i+k-1]] += 1
            if len(map) == k: res = max(res,total)
        return res
        