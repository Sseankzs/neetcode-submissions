class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i = 0
        j = len(heights) - 1
        maxA = 0
        while j > i:
            A = (j - i) * min(heights[i], heights[j]) 
            if A > maxA:
                maxA = A
            if heights[i] < heights[j]:
                i += 1
            elif heights[i] > heights[j]:
                j -= 1
            else: 
                if heights[i+1] > heights[j-1]:
                    i += 1
                else:
                    j -= 1
        return maxA