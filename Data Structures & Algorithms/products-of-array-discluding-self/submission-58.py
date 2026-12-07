class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        prefix = [nums[0]]
        for i in range(1,len(nums)):
            prefix.append(nums[i]*prefix[i-1])

        posfix =[0]*(len(nums)-1)
        posfix.append(nums[len(nums)-1])
        for i in range(len(nums)-2,-1,-1):
            posfix[i] = nums[i]*posfix[i+1]

        product = []
        for i in range(len(nums)):
            pre = prefix[i-1] if i > 0 else 1
            pos = posfix[i+1] if i < len(nums)-1 else 1
            product.append(pre*pos)

        return product


