class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        maxCount = 0
        currCount = 0
        for i in range(len(nums)):
            if nums[i] == 1:
                currCount += 1
                if currCount > maxCount:
                    maxCount = currCount
            else: 
                 currCount = 0


        return maxCount
