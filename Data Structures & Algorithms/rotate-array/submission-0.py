class Solution:
    def reverse(self, nums: List[int], l : int, r : int):
        while l < r:
            nums[l], nums[r] = nums[r], nums[l]
            l += 1
            r -= 1
        return nums

    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        k = k % len(nums)

        self.reverse(nums, 0, len(nums) - 1)

        # [5,4,3,2,1]  k = 2
        # [4,5,1,2,3]
        #do 54 first
        self.reverse(nums, 0, k-1)

        self.reverse(nums, k, len(nums) - 1)

