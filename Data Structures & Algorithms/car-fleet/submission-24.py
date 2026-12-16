class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        arr = sorted(zip(position,speed), reverse = True)
        preEnd = 0
        res = 0
        for p, s in arr:
            time = (target-p) / s
            if time > preEnd:
                res += 1
                preEnd = time
        return res