class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        num_map = {}
        for i, num in enumerate(numbers):
            complement = target - num
            if complement in num_map:
                return [num_map[complement]+1, 1+i]
            num_map[num] = i