class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        nums.sort()
        res = set()
        m = int(len(nums) / 3)
        for i in range(len(nums)):
            if nums[i] not in res:
                if (i + m < len(nums)) and nums[i + m] == nums[i]:
                    res.add(nums[i])

        return list(res)
