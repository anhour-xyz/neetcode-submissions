class Solution:
    def maxScore(self, s: str) -> int:
        prefix = []
        cnt0 = 0
        for i in range(len(s)-1):
            if s[i] == "0":
                cnt0 += 1
            prefix.append(cnt0)

        cnt1 = 0
        res = 0
        for i in range(len(s)-1,0,-1):
            if s[i] == "1":
                cnt1 += 1
            res = max(res, cnt1 + prefix[i-1])
        return res