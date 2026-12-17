class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = {0 : 0}
        def dfs(amt):
            if amt in dp:
                return dp[amt]
            dp[amt] = float("inf")
            for coin in coins:
                if amt - coin >= 0:
                    dp[amt] = min(dp[amt], 1 + dfs(amt - coin))
            return dp[amt]
        res = dfs(amount)
        return res if res != float("inf") else -1