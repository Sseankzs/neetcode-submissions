class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        count = defaultdict(int)
        res = []

        for i in nums:
            count[i] += 1
            if len(count) <= 2: 
                continue
            new_count = defaultdict(int)
            for n, c in count.items():
                if c > 1:
                    new_count[n] = c - 1
            count = new_count
        
        for i in count:
            if nums.count(i) > len(nums) // 3:
                res.append(i)

        return res