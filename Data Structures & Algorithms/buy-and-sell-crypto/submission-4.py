class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minP = float("inf")
        res = 0
        for i in prices:
            minP = min(i, minP)
            res = max(res, i - minP) 
            
        return res