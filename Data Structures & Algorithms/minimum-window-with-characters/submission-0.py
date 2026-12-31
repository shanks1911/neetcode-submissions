from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        left = 0
        right = 0

        t_count = Counter(t)
        need = len(t_count)
        win_count = Counter()
        have = 0
        result = ""
        min_len = float("inf")

        if not s or not t:
            return ""

        for right in range(len(s)):
            if s[right] in t_count:
                win_count[s[right]] += 1

                if s[right] in t_count and win_count[s[right]] == t_count[s[right]]:
                    have += 1

            while have == need:
                if right - left + 1 < min_len:
                    min_len = right - left + 1
                    result = s[left:right + 1]
                if s[left] in t_count:
                    win_count[s[left]] -= 1

                    if win_count[s[left]] < t_count[s[left]]:
                        have -= 1

                left += 1

        return result