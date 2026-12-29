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
                start[k] = [i]
                k += 1
        # add subsequent sequences
        for j in start:
            for i in j:
                if i + 1 in numset:
                    j.append(i + 1)
        # get longest sequence
        for c in start:
            if len(c) > longest:
                longest = len(c)
        return longest
