class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean = ''.join(ch.lower() for ch in s if ch.isalnum())
        for i in range(0, len(clean)):
            if i == len(clean) - 1 - i:
                break
            if clean[i] != clean[len(clean) - 1 - i]:
                print(clean[i])
                print(clean[len(clean) - 1 - i])
                return False
        return True