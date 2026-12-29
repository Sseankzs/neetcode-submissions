class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort()
        l = 0
        r = len(people) - 1
        res = 0 
        while r >= l:
            balance = limit - people[r]
            res += 1
            r -= 1
            if people[l] <= balance:
                l += 1
        return res
