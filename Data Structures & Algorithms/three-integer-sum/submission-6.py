class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        res = []
        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            target = - nums[i]
            k = i + 1
            j = len(nums) - 1
            while k < j:
                if nums[j] + nums[k] == target:
                    res.append([nums[i], nums[j], nums[k]])
                    j -= 1
                    k += 1
                    while k < j and nums[j] == nums [j + 1]:
                        j -= 1
                    while k < j and nums[k] == nums [k - 1]:
                        k += 1
                    continue
                if k == i:
                    k += 1
                    continue
                if j == i :
                    j -= 1
                    continue
                elif nums[j] + nums[k] < target:
                    k += 1
                else:
                    j -= 1
        return res
                