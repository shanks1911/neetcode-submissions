class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        result = []
        for i in range(n):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            left = i+1
            right = n-1

            target = -nums[i]

            while left < right:
                if nums[left] + nums[right] == target:
                    temp = [-target, nums[left], nums[right]]
                    
                    left += 1
                    right -= 1

                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1
                    result.append(temp)
                elif nums[left] + nums[right] > target:
                    right -= 1
                else:
                    left += 1
        return result
        