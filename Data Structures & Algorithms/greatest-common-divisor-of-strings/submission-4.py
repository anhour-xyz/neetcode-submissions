class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        minLen = min(len(str1), len(str2))

        for i in range(minLen,1,-1):
            if len(str1) % i or len(str2) % i: continue
            check = True
            cur = None
            for j in range(0,len(str1),i):
                if not cur:
                    cur = str1[:i]
                if str1[j:j+i] != cur: 
                    check = False
                    break
            for j in range(0,len(str2),i):
                if str2[j:j+i] != cur:
                    check = False
                    break
            if check: return cur
        return ""
