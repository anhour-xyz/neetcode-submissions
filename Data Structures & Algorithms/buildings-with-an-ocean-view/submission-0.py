class Solution:
    def findBuildings(self, heights: List[int]) -> List[int]:
        stack = []
        for i in range(len(heights)-1,-1,-1):
            if stack and heights[i] <= heights[stack[-1]]:
                continue

            stack.append(i)

        return stack[::-1]