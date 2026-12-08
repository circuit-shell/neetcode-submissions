class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        closers = {")": "(", "]": "[", "}": "{"}
        for char in s:
            if char not in closers:
                stack.append(char)
            if char in closers:
                if len(stack) ==0:
                    return False
                opener = closers[char]
                peek = stack[-1]
                if opener != peek:
                    return False
                else: 
                    stack.pop()
            
        return True if len(stack) == 0 else False
