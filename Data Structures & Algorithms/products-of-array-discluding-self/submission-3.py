class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [[] for _ in range(len(nums))]
        right = 1

        for i in range(len(nums)):
            if (i == 0):
                res[i] = 1
            else: 
                res[i] = res[i-1] * nums[i-1]
        for i in range(len(nums) - 1, -1, -1):
            if (i == len(nums) - 1):
                right = 1
            else: 
                right = right * nums[i+1]
            res[i] *= right           
        return res