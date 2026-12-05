class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        for c in s:
            if c != ']':
                stack.append(c)
            else:
                word = ""
                while stack[-1] != '[':
                    word = stack.pop() + word
                n = ""
                stack.pop()
                while stack and stack[-1].isdigit():
                    n = stack.pop() + n
                stack.append(int(n) * word)
        return ''.join(stack)