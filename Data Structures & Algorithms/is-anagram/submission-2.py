class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freqS = {}
        freqT = {}

        if len(s) != len(t):
            return False

        for i in range(len(s)):
            if s[i] in freqS:
                freqS[s[i]] += 1
            else: 
                freqS[s[i]] = 1
            if t[i] in freqT:
                freqT[t[i]] += 1
            else: 
                freqT[t[i]] = 1


        for el in freqS:
            if el not in freqT:
                return False
            if freqT[el] != freqS[el]:
                return False
        
        return True 





        
        