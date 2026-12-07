class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:

        i = 0
        j = 0
        occurrences = 0
        while i < len(nums):
            if nums[i] != val :
                occurrences += 1
                nums[j] = nums[i]
                j += 1
            i += 1

        return occurrences



    



        