class Solution:
    def rob(self, nums: List[int]) -> int:
        cache = {}
        def robHouse(i):
            if i in cache:
                return cache[i]
            if i >= len(nums):
                return 0
            cache[i] = max(robHouse(i + 1), robHouse(i + 2) + nums[i])
            return cache[i]
        return robHouse(0)