class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        for c in s:
            if c != ']':
                stack.append(c)
            else:
                word = ""
                while stack[-1] != "[":
                    word = stack.pop() + word
                stack.pop()
                n = ""
                while stack and stack[-1].isdigit():
                    n = stack.pop() + n
                stack.append(word * int(n))
        return ''.join(stack)