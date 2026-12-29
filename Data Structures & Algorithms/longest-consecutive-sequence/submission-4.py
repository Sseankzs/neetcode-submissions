class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset = set(nums)
        start = [[] for _ in range(len(nums))]
        k = 0
        longest = 1
        # add all start to a list
        if nums == []:
            return 0
        for i in numset:
            if i - 1 not in numset:
                num = i
                length = 0
                while num in numset:
                    start[k].append(num)
                    num += 1
                    length += 1
                k += 1
                if length > longest:
                    longest = length
        print(start)
        return longest