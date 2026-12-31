class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        s = "".join(char for char in s.lower() if char.isalnum() )
        i = 0
        j = len(s) - 1
        
        return s[::-1] == s