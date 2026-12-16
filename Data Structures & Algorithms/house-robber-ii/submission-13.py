class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        cache = {}
        def robHouse(i, flag):
            if (i, flag) in cache:
                return cache[(i, flag)]
            if i >= len(nums) or (flag and i == len(nums) - 1):
                return 0
            cache[(i, flag)] = max(robHouse(i + 1, flag), robHouse(i + 2, (flag or (i == 0))) + nums[i])
            return cache[(i, flag)]
        return max(robHouse(0, True), robHouse(1, False))