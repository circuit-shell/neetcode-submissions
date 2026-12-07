class Solution:
    def isPalindrome(self, s: str) -> bool:

        clean = ""
        nums = set(["0","1","2","3","4","5","6","7","8","9"])
        for i in s:
            if "a" <= i <= "z" or "0" <= i <= "1" :
                clean += i
            elif "A" <= i <= "Z":
                clean +=  chr(ord(i) +32)
        print(clean)

        return clean == clean[::-1]
                