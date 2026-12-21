class Solution:
    def isHappy(self, n: int) -> bool:
        visit = set()
        while n != 1:
            temp = 0
            while n:
                temp += (n % 10) ** 2
                n //= 10

            if temp in visit: return False
            visit.add(temp)
            n = temp
        return True
