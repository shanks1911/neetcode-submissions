from collections import Counter

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        slow = 0
        hashmap = Counter()
        max_freq = 0
        max_len = 0

        for fast in range(len(s)):
            if s[fast] not in hashmap:
                hashmap[s[fast]] = 1
            else:
                hashmap[s[fast]] += 1
            max_freq_hashmap = max(hashmap.values())
            max_freq = max(max_freq, max_freq_hashmap)
            while (fast - slow + 1) - max_freq > k:
                hashmap[s[slow]] -= 1
                slow += 1
            max_len = max(max_len, fast - slow + 1)

        return max_len