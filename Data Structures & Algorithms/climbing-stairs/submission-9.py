class Solution:
    def climbStairs(self, n: int) -> int:
        cache = {}
        def stepToEnd(i):
            if i in cache:
                return cache[i]
            if i >= n - 1:
                return 1
            cache[i] = stepToEnd(i + 1) + stepToEnd(i + 2)
            return cache[i]
        return stepToEnd(0)