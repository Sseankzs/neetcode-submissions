class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = ''.join(ch.lower() for ch in s if ch.isalnum())
        for i in range(0, len(s)):
            if i == len(s) - 1 - i:
                break
            if s[i] != s[len(s) - 1 - i]:
                return False
        return True