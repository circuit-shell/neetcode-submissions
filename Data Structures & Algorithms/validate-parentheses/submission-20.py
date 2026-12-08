class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        closers = {")": "(", "]": "[", "}": "{"}
        for char in s:
            if char not in closers:
                stack.append(char)
            if char in closers:
                if not stack or closers[char] != stack[-1]:
                    return False
                stack.pop()
            
        return not stack
