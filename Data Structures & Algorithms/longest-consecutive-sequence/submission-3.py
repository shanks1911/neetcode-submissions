class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        max_set = set()
        nums = set(nums)
        for num in nums:
            if num - 1 not in nums:
                max_set.add(num)
        max_len = 0
        for num in max_set:
            counter = 1
            current = num
            while current + 1 in nums:
                counter += 1
                current += 1

            max_len = max(max_len, counter)

        return max_len


        