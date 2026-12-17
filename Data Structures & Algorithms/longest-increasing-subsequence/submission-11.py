class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        cache = {}
        def dfs(i):
            if i in cache:
                return cache[i]
            cache[i] = 1
            for j in range(i + 1, len(nums)):
                if nums[j] > nums[i]:
                    cache[i] = max(cache[i], 1 + dfs(j))
            return cache[i]
        maxRes = -1
        for i in range(len(nums)):
            maxRes = max(maxRes, dfs(i))
        return maxRes