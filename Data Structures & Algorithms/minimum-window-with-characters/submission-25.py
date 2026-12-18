class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s): return ''
        map = defaultdict(int)
        for c in t:
            map[c] += 1
        visit = set()
        l = 0
        check = defaultdict(int)
        minLen = float('inf')
        res = []

        for r in range(len(s)):
            if s[r] in map:
                check[s[r]] += 1
                if check[s[r]] >= map[s[r]]:
                    visit.add(s[r])
            while len(map) == len(check) and len(visit) == len(map):
                if r - l + 1 < minLen:
                    minLen = r - l + 1
                    res = [l,r]
                if s[l] in check:
                    check[s[l]] -= 1
                    if check[s[l]] < map[s[l]]:
                        visit.remove(s[l])
                l += 1
        return s[res[0]:res[1]+1] if res != [] else ''
