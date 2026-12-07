class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n = len(nums)
        output=[0]*2*n
        for i in range(2*n):
            if i < len(nums):
                output[i]=nums[i]
            else: 
                output[i]=nums[i-n]
        return output
        