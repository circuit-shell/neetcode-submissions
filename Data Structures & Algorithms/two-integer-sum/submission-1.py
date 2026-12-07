class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        seen = {}
        for idx, num in enumerate(nums):
            # x + num = target
            if target - num in seen:
                return [seen[target-num],idx]
            else: 
                seen[num] = idx
        
            
        