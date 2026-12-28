class Solution:
    def countGoodArrays(self, nums: list[int]) -> int:
        MOD = 10**9 + 7
        dp = [0] * 102

        for j in range(1, nums[0] + 1):
            dp[j] = 1

        for i in range(1, len(nums)):
            temp = [0] * 102

            for j in range(1, nums[i] + 1):
                temp[j] = (dp[j-1] + dp[j] + dp[j+1]) % MOD

            dp = temp

        return sum(dp) % MOD