class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        closers = {")": "(", "]": "[", "}": "{"}

        if len(s) <= 1:
            return False
        for char in s:
            print("holi",char, stack)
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
