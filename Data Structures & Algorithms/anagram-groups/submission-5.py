class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        output = {}

        for word in strs:
            key = [0] * 26
            for char in word:
                charIdx = ord(char) - ord('a')
                key[charIdx] += 1
            keyTuple = tuple(key)
            if keyTuple in output:
                output[keyTuple].append(word) 
            else:
                output[keyTuple]=[word]

        return list(output.values())

        








        