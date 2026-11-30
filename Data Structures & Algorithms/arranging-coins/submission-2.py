class Solution:
    def arrangeCoins(self, n: int) -> int:
        level = 0
        put = 1

        while n >= put:
            level += 1
            n -= put
            put += 1
        return level