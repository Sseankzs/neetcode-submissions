class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1count = [0] * 26
        s2count = [0] * 26
        matches = 0
        l = 0
        if len(s1) > len(s2):
            return False
        #initialize count in initial window
        for c in range(len(s1)):
            s1count[ord(s1[c]) - ord('a')] += 1
            s2count[ord(s2[c]) - ord('a')] += 1

        #count matches for intial window
        for m in range(26):
            if s2count[m] == s1count[m]:
                matches += 1
        
        for r in range(len(s1), len(s2)): 
            if matches == 26:
                return True 
            index = ord(s2[r]) - ord('a')
            #add new r into char; check if matching
            s2count[index] += 1
            if (s2count[index] == s1count[index]):
                matches += 1
            # if previously was 1, and now 0, but previously matched, now doesnt.
            elif (s1count[index] + 1 == s2count[index]):
                matches -= 1


            index = ord(s2[l]) - ord('a')
            #remove l in count; check if removed char is matching, iterate l
            s2count[index] -= 1
            if (s2count[index] == s1count[index]):
                matches += 1
            elif (s1count[index] - 1 == s2count[index]):
                matches -= 1
            l += 1
            
        if matches == 26:
                return True
        return False
            