class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        minLen = float('inf')
        for s in strs:
            if len(s) < minLen:
                target = s
                minLen = len(s)
        
        for s in strs:
            for i in range(len(target)):
                if s[i] != target[i]:
                    target = target[:i]
                    break
        return target