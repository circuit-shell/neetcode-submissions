
from collections import Counter

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        x = Counter(nums)
        if len(x.values()) == 0: 
            return False
        return True if max(x.values()) > 1 else False
         