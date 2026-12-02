class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        uniquePathsCoord = {}
        def dfs(r, c):
            if (r, c) in uniquePathsCoord:
                return uniquePathsCoord[(r, c)]
            if r > m or c > n:
                return 0
            if r == m - 1 and c == n - 1:
                return 1
            uniquePathsCoord[(r, c)] = dfs(r + 1, c) + dfs(r, c + 1)
            return uniquePathsCoord[(r, c)]
        return dfs(0,0)