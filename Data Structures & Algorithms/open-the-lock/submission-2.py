class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        if "0000" in deadends:
            return -1

        def check(lock):
            res = []
            for i in range(4):
                digit = str((int(lock[i]) + 1) % 10)
                res.append(lock[:i] + digit + lock[i+1:])
                digit = str((int(lock[i]) - 1 + 10) % 10)
                res.append(lock[:i] + digit + lock[i+1:])
            return res

        q = deque()
        q.append(["0000",0])
        visit = set(deadends)
        while q:
            for _ in range(len(q)):
                lock, turns = q.popleft()
                if lock == target: return turns
                for nei in check(lock):
                    if nei not in visit:
                        visit.add(nei)
                        q.append([nei,turns+1])
        return -1
