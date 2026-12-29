class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        for i in range(len(nums)):
            if nums[i] < 0:
                nums[i] = 0

        for i in range(len(nums)):
            num = abs(nums[i])
            if 1 <= num <= len(nums):
                index = num - 1
                if nums[index] > 0:
                    nums[index] = -nums[index]
                if nums[index] == 0:
                    nums[index] = -num
        for i in range(len(nums)):
            if nums[i] >= 0:
                return i + 1
        return len(nums) + 1
