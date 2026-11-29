class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        i = j = 0
        n = len(needle)
        while i < len(haystack) and j < len(needle):
            if haystack[i] == needle[j]:
                j += 1
                if j == n: return i - n + 1
                i += 1
            else:
                i = i - j + 1
                j = 0
        return -1