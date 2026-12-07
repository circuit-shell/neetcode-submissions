class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        for i in range(len(nums)):
            dif = target - nums[i]
            if dif in hashmap:
                return [hashmap[dif],i]
            else:
                hashmap[nums[i]] = i
        


        