class Solution:
    def minAddToMakeValid(self, s: str) -> int:
        openN = closeN = 0
        for c in s:
            if c == "(":
                openN += 1
            elif openN > 0:
                openN -= 1
            else:
                closeN += 1
        return openN + closeN