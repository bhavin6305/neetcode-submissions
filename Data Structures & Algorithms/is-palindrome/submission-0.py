class Solution:
    def isPalindrome(self, s: str) -> bool:
        str1 = "".join(c for c in s.lower() if c.isalnum())
        str2 = str1[::-1]
        if str1 == str2:
            return True
        return False