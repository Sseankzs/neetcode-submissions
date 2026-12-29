class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [[] for _ in range(len(nums))]
        left = [[] for _ in range(len(nums))]
        right = [[] for _ in range(len(nums))]
        for i in range(len(nums) - 1, -1, -1):
            if (i == len(nums) - 1):
                right[i] = nums[i]
            else: 
                right[i] = right [i+1] * nums[i]
        for i in range(len(nums)):
            if (i == 0):
                left[i] = nums[i]
            else: 
                left[i] = left[i-1] * nums[i]

        for i in range(len(nums)):
            if (i == 0):
                res[i] = right[i+1]
            elif (i == len(nums) - 1):
                res[i] = left[i-1]
            else:
                res[i] = left[i-1] * right[i+1]
        print(left)
        print(right)
        print(res)
        return res