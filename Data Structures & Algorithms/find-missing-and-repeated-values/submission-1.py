class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        check = set()
        for arr in grid:
            for n in arr:
                if n in check: repeat = n
                check.add(n)
        
        for i in range(1,len(grid)**2 + 1):
            if i not in check: return [repeat,i]