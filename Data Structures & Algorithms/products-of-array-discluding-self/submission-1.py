class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        length = len(nums)
        output = [1] * length

        # prefix and postfix solution with O(n) complexity
        prefix = 1
        for i in range(0, length):
            output[i] = prefix
            prefix *= nums[i]
        
        postfix = 1
        for i in range(length-1,-1,-1): #backwards traversing
            output[i] *= postfix
            postfix *= nums[i]
        return output


        