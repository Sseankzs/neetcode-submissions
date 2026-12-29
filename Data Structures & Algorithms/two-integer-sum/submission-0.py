class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        prevMap = {}
        for index in range(0, len(nums)):
            remainder = target - nums[index]
            if remainder in prevMap:
                return [prevMap[remainder], index]
            prevMap[nums[index]] = index
