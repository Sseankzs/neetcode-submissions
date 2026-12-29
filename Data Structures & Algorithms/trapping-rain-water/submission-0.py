class Solution:
    def trap(self, height: List[int]) -> int:
        l, r = 1, len(height) - 2
        lmax, rmax = height[0], height[-1]
        res = 0 
        while r >= l:
            if lmax <= rmax:
                res += max(0, lmax - height[l])
                
                lmax = max(lmax, height[l])
                l += 1
            else:
                res += max(0, rmax - height[r])
                
                rmax = max(rmax, height[r])
                r -= 1
        return res