class Solution:

    def rob_linear(self, nums: List[int]) -> int:
        dp = [0]*len(nums)

        if len(nums) == 1:
            return nums[0]
        elif len(nums) == 2:
            return max(nums[1],nums[0])
        else:
            dp[0], dp[1] = nums[0], max(nums[0], nums[1])
            for i in range(2,len(nums)):
                dp[i] = max(dp[i-1], dp[i-2]+nums[i])
            
            return dp[-1]

    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        return max(
            self.rob_linear(nums[1:]),
            self.rob_linear(nums[:-1])
        )