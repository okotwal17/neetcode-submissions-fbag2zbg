class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        q = deque()
        # Getting treasure chests in queue for bfs
        ROWS, COLS = len(grid), len(grid[0])
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    q.append((r, c))
        # doing bfs
        landCell = 2147483647
        directions = [[1, 0], [-1, 0], [0, -1], [0, 1]]
        level = 1
        while q:
            n = len(q)
            for i in range(n):
                r, c = q.popleft()
                for dr, dc in directions:
                    newR, newC = r + dr, c + dc
                    if (
                        newR >= 0
                        and newC >= 0
                        and newR < ROWS
                        and newC < COLS
                        and grid[newR][newC] == landCell
                    ):
                        grid[newR][newC] = level
                        q.append((newR, newC))
            level += 1
