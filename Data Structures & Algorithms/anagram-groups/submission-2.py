def getStringKey(s):
    key_places = [0] * 26
    for char in s:
        key_places[ord(char) - 97] += 1
    return ".".join(map(str, key_places))

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}

        for s in strs:
            key = getStringKey(s)
            if key in groups:
                groups[key].append(s)
            else:
                groups[key] = [s]
        return list(groups.values())
        


        
