class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        mid = len(s)//2
        i = 0
        
        while i < mid:
            s[i], s[len(s)-1-i] = s[len(s)-1-i], s[i]
            i+=1
            