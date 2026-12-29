class Solution:
    def minWindow(self, s: str, t: str) -> str:

        if t == "":
            return ""
        
        tcount = {}
        for i in t:
            tcount[i] = tcount.get(i, 0) + 1
        window = {}      
        have = 0
        need = len(tcount)
        res = [-1, -1]
        reslen = float("inf")

        

        l = 0
        for r in range(len(s)):
            window[s[r]] = window.get(s[r], 0) + 1
            if (s[r] in tcount) and (window[s[r]] == tcount[s[r]]):
                have += 1
            while have == need:
                #if curr window is smaller than res length, replace res and reslen
                if (r - l + 1) < reslen:
                    res = [l, r]
                    reslen = r - l + 1

                
                window[s[l]] -= 1
                if (s[l] in tcount) and (window[s[l]] < tcount[s[l]]):
                    have -= 1
                l += 1
        l, r = res
        return s[l : r + 1] if reslen != float("inf") else ""

