class Solution:
    def heightChecker(self, heights: List[int]) -> int:
        temp = heights.copy()
        temp.sort()
        res = 0
        for i in range(len(heights)):
            if heights[i] != temp[i]:
                res += 1
        return res