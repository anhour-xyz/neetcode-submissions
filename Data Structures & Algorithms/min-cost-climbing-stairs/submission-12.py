class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        one, two = 0, 0
        for i in range(2,len(cost)+1):
            one, two = two, min(one + cost[i-2], two + cost[i-1])

        return two