class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = 0
        l = 0
        maxf = 0
        count = {}
        #r-l+1 is the length of the window
        
        for r in range(len(s)):
            count[s[r]] = 1 + count.get(s[r], 0)

            #to check if window is valid, length of window - max f < k 
            #move left until valid
            while (r-l+1 - max(count.values())) > k:
                count[s[l]] = count.get(s[l], 0) - 1
                l += 1

            # if window is valid find the res by
            res = max(res, r-l+1)


        return res