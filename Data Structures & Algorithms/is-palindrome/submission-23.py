def is_val(c):
    return "a" <= c <= "z" or "A" <= c <= "Z" or "0" <= c <= "9"

def is_equal(a, b):
    # Case-insensitive comparison without using lower()
    if a == b:
        return True
    # If characters are letters, check if they differ only by case
    if ('a' <= a <= 'z' and 'A' <= b <= 'Z' and ord(a) - ord('a') == ord(b) - ord('A')) or \
       ('A' <= a <= 'Z' and 'a' <= b <= 'z' and ord(a) - ord('A') == ord(b) - ord('a')):
        return True
    return False

class Solution:
    def isPalindrome(self, s: str) -> bool:
        l = 0
        r = len(s) - 1 

        while l < r:
            # Skip non-alphanumeric characters
            while l < r and not is_val(s[l]):
                l += 1
            while l < r and not is_val(s[r]):
                r -= 1
                
            # Compare characters
            if not is_equal(s[l], s[r]):
                return False
            
            # Move pointers
            l += 1
            r -= 1
            
        return True

            



