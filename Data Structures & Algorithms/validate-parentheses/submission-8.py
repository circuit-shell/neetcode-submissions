class Solution:
    def isValid(self, s: str) -> bool:
        # Empty string is valid
        if len(s) == 0:
            return True
            
        stack = []
        
        # Define mapping of closing to opening brackets
        closings = {')': '(', '}': '{', ']': '['}
        openings = set(["(","{","["])
        
        for char in s:
            # If it's an opening bracket, push to stack
            if char in openings:
                stack.append(char)
            # If it's a closing bracket
            elif char in closings:
                # Check if stack is empty or if the top doesn't match
                if not stack or stack.pop() != closings[char]:
                    return False
            # If it's any other character (which shouldn't be in valid input)
            else:
                return False
                
        # If stack is empty, all brackets were matched
        return len(stack) == 0


        