class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = [1] * len(nums)
        # prefix and postfix solution with O(n) complexity
        prefix = 1
        for i in range(0, len(nums)):
            output[i] = prefix
            prefix *= nums[i]
        
        postfix = 1
        for i in range(len(nums)-1,-1,-1): #backwards traversing
            output[i] *= postfix
            postfix *= nums[i]
        return output


        