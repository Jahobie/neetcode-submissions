'''      1 2 4 6
prefix:  1 2 8 48
postfix:48 48 24 6

result: 48 24 12 8
'''

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [0] * len(nums)
        postfix = [0] * len(nums)

        prefix[0] = nums[0]
        postfix[len(nums) -1 ] = nums[len(nums)-1]

        for i in range(1, len(nums)):
            prefix[i] = nums[i] * prefix[i-1]
        
        for i in range(len(nums)-2, -1, -1):
            postfix[i] = nums[i] * postfix[i + 1]

        res = [0] * len(nums)


        for i in range(len(nums)):
            pre = prefix[i-1] if i > 0 else 1
            post = postfix[i+1] if i < len(nums) -1 else 1
            res[i] = pre * post
        return res
             








    
        