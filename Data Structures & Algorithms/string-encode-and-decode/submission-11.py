class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        if not strs: return ""
        for s in strs:
            res += s
            res += "~"
        return res

    def decode(self, s: str) -> List[str]:
        if not s: return []
        res = []
        i = 0
        while i < len(s):
            temp = ""
            while s[i] != '~':
                temp += s[i]
                i += 1
            res.append(temp)
            i += 1
        return res