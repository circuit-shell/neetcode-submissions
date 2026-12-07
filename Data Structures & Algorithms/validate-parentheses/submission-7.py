class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) < 2:
            return False

        stack = []
        for char in s:
            print(stack, "hel" , char == "]", char)

            if char == '(':
                stack.append('(')
            if char == '{':
                stack.append('{')
            if char == '[':
                stack.append('[')

            if char == ")" and len(stack) > 0 and stack[-1] == "(":
                stack.pop()
            elif char == ")" and len(stack) > 0 and stack[-1] != "(":
                return False
            elif char == ")" and len(stack) == 0 :
                return False

            if char == "}" and len(stack) > 0 and stack[-1] == "{":
                stack.pop()
            elif char == "}" and len(stack) > 0 and stack[-1] != "{":
                return False
            elif char == "}" and len(stack) == 0 :
                return False

            if char == "]"  and len(stack) > 0 and stack[-1] == "[":
                stack.pop()
            elif char == "]" and len(stack) > 0 and stack[-1] != "[" :
                return False
            elif char == "]" and len(stack) == 0 :
                return False
        
            
        return True if len(stack) == 0 else False

            


        