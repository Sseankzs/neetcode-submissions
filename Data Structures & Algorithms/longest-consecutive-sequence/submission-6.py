class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset = set(nums)
        longest = 1
        if nums == []:
            return 0
        for i in numset:
            if i - 1 not in numset:
                num = i
                length = 0
                while num in numset:
                    num += 1
                    length += 1
                if length > longest:
                    longest = length
        return longest
