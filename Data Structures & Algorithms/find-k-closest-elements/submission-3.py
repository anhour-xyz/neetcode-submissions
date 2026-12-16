class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        total = 0
        minDiff = float('inf')
        for i in range(k):
            total += abs(x-arr[i])
        if total < minDiff: 
            minDiff = total
            res = [0,k]

        for i in range(1,len(arr)-k+1):
            total -= abs(arr[i-1]-x)
            total += abs(arr[i+k-1]-x)
            if total < minDiff:
                minDiff = total
                res = [i,i+k]
        
        return arr[res[0]:res[1]]