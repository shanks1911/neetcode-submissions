import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hash_map = {}
        for i in nums:
            hash_map[i] = hash_map.get(i, 0) + 1

        # Find the k largest keys from the hash_map.
        # The 'key=hash_map.get' tells nlargest to use the dictionary's
        # values as the criteria for finding the largest elements.
        return heapq.nlargest(k, hash_map.keys(), key=hash_map.get)