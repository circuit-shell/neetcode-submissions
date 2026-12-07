class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean = ""
        for i in s:
            if "a" <= i <= "z" or "0" <= i <= "1" :
                clean += i
            elif "A" <= i <= "Z":
                clean +=  chr(ord(i) +32)
        return clean == clean[::-1]
                