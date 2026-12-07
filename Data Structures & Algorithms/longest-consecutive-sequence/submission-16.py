class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        dic = set(nums)
        longest = 0

        for n in dic:
            if (n-1) not in dic:
                current_len = 1
                while (current_len + n) in dic:
                    current_len += 1
                longest = max(longest, current_len)
        return longest


                

                



        