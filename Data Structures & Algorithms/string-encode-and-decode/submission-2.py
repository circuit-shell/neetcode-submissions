class Solution:

    def encode(self, strs: List[str]) -> str:
        output = ""
        delim = "#"
        for s in strs:
            output+= str(len(s))+delim+s
        return output

    def decode(self, s: str) -> List[str]:
        out = []
        i = 0
        len_str = ""
        while i < len(s):
            if s[i] == "#":
                len_int = int(len_str)
                len_str = ""
                out.append(s[i+1:i+len_int+1])
                i+= len_int +  1
            else:
                len_str += s[i]
                i+= 1
        return out
