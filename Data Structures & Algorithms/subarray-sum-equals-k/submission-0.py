class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix = defaultdict(int)
        prefix[0] += 1
        res, csum = 0, 0
        for n in nums:
            csum += n
            diff = csum - k
            
            res += prefix.get(diff, 0)
            prefix[csum] = 1 + prefix.get(csum, 0)

        return res