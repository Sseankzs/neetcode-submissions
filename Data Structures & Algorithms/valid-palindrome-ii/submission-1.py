class Solution:
    def validPalindrome(self, s: str) -> bool:
        def isPalindrome(l: int, r: int) -> bool:
            while (l < r):
                if s[l] != s[r]:
                    return False
                l += 1
                r -= 1
            return True
        l = 0
        r = len(s) - 1
        while l < r:
            if s[l] != s[r]:
                return isPalindrome(l + 1, r) or isPalindrome(l, r - 1)
            l += 1
            r -= 1
        return True













        delete = 1
        l = 0
        r = len(s) - 1
        while l < r:
            if s[l] != s[r]:
                if delete == 0:
                    return False
                delete -= 1
                if s[l + 1] == s[r]:
                    l += 1
                elif s[l] == s[r - 1]:
                    r -= 1
                else:
                    return False
            else:
                l += 1
                r -= 1
        return True