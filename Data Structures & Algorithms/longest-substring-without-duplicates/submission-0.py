class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window = []
        win_ptr = 0
        str_ptr = 0
        max_len = 0

        for str_ptr in range(len(s)):
            if s[str_ptr] not in window:
                window.append(s[str_ptr])
                max_len = max(max_len, len(window))
            elif s[str_ptr] in window:
                win_ptr = window.index(s[str_ptr])
                window = window[win_ptr+1:]
                window.append(s[str_ptr])
                max_len = max(max_len, len(window))

        return max_len