class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        final = 0
        sell = float('-inf')
        buy = prices [0]
        for i, e in enumerate(prices):
            sell = prices[i]
            if buy < sell:
                difference = sell - buy
                if difference > final:
                    final = difference
            else:
                buy = prices[i]
        return final            