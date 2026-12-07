from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        c = Counter(nums)

        print
        
        vals = sorted(c.keys(), key=c.get)
        return vals[::-1][0:k]
    




        