from collections import Counter

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t): 
            return False
        cs = Counter(s)
        ct = Counter(t)

        print(cs,ct)

        for char in cs:
            if char in ct and ct[char] == cs[char]:
                continue
            else: 
                return False
        
        return True