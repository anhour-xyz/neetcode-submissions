class Solution:
    def tribonacci(self, n: int) -> int:
        one, two, three = 0, 1, 1
        if n <= 1: return n
        for _ in range(3,n+1):
            one, two, three = two, three, one + two + three
        return three