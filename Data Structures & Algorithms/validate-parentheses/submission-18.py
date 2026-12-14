class Solution:
    def isValid(self, s: str) -> bool:
        map = {'(':')', '[':']', '{':'}'}
        stack = []
        for c in s:
            if c in map:
                stack.append(map[c])
            else:
                if not stack or c != stack.pop(): return False
        return len(stack) == 0