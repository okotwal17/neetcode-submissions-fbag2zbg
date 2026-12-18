class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        # Gathering all rotten fruit for a bfs
        ROWS, COLS = len(grid), len(grid[0])
        q = deque()
        totalFruit = 0
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    totalFruit += 1
                if grid[r][c] == 2:
                    q.append((r, c))
        # Doing the bfs
        level = 0
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        while q and totalFruit > 0:
            level += 1
            n = len(q)
            for i in range(n):
                r, c = q.popleft()
                for dr, dc in directions:
                    newR, newC = r + dr, c + dc
                    if newR >= 0 and newC >= 0 and newR < ROWS and newC < COLS and grid[newR][newC] == 1:
                        totalFruit -= 1
                        grid[newR][newC] = 2
                        q.append((newR, newC))
        return level if totalFruit == 0 else -1
