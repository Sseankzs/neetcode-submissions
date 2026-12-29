class Solution:
    def isPalindrome(self, s: str) -> bool:
        if not s:
            return True
        j = len(s) - 1
        for i in range(0, len(s)):
            if i == j:
                break
            if not s[i].isalnum():
                continue
            while not s[j].isalnum():
                j -= 1
            if s[i].lower() != s[j].lower():
                return False
            j -= 1
        return True