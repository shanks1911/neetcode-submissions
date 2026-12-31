class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hash_s = {}
        for i in s:
            if i not in hash_s:
                hash_s[i] = 1
            else:
                hash_s[i] += 1
        hash_t = {}
        for i in t:
            if i not in hash_t:
                hash_t[i] = 1
            else:
                hash_t[i] += 1
        return hash_s == hash_t
        