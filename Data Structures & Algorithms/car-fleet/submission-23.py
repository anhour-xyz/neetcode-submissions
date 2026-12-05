class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        arr = sorted(zip(position,speed),reverse = True)
        preEnd = 0
        res = 0
        for p, s in arr:
            t = (target-p) / s
            if t > preEnd:
                res += 1
                preEnd = t
        return res