class Solution:
    def minimumCost(self, nums: list[int], cost: list[int], k: int) -> int:
        n = len(nums)

        nums_prefix = [0] * (n + 1)
        cost_prefix = [0] * (n + 1)

        for i in range(n):
            nums_prefix[i + 1] = nums_prefix[i] + nums[i]
            cost_prefix[i + 1] = cost_prefix[i] + cost[i]

        dp = [0] * (n + 1)

        for start in range(n - 1, -1, -1):
            dp[start] = float("inf")

            for end in range(start, n):
                nums_sum = nums_prefix[end + 1]

                segment_cost = (
                    cost_prefix[end + 1] - cost_prefix[start]
                )

                suffix_cost = cost_prefix[n] - cost_prefix[start]

                current = (
                    nums_sum * segment_cost
                    + k * suffix_cost
                    + dp[end + 1]
                )

                dp[start] = min(dp[start], current)

        return dp[0]