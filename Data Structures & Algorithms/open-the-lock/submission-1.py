class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        if '0000' in deadends: return -1
        q = deque()
        q.append(["0000",0])
        visit = set(deadends)

        def check(cur):
            res = []
            for i in range(4):
                digit = str((int(cur[i])+1) %10)
                res.append(cur[:i] + digit + cur[i+1:])
                digit = str((int(cur[i])-1+10) %10)
                res.append(cur[:i] + digit + cur[i+1:])
            return res

        while q:
            for _ in range(len(q)):
                cur, step = q.popleft()
                if cur == target:
                    return step
                for nei in check(cur):
                    if nei not in visit:
                        visit.add(nei)
                        q.append([nei,step+1])
        return -1
