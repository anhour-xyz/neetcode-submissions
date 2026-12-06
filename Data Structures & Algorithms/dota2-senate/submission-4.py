class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        stack = []
        q = deque(senate)
        while q:
            c = q.popleft()
            if not stack:
                stack.append(c)
                continue
            if c == stack[-1]:
                stack.append(c)
            else:
                q.append(stack.pop())
        return "Radiant" if stack[0] == "R" else "Dire"
