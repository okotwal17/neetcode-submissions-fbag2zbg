class Solution:
    def solve(self, board: List[List[str]]) -> None:
        ROWS, COLS = len(board), len(board[0])
        q = deque()
        for r in range(ROWS):
            q.append((r, 0))
            q.append((r, COLS - 1))
        for c in range(COLS):
            q.append((0, c))
            q.append((ROWS - 1, c))
        
        directions = [[1, 0], [0, 1], [0, -1], [-1, 0]]
        #Defining dfs function
        def dfs(r, c):
            if r < 0 or c < 0 or r >= ROWS or c >= COLS or board[r][c] != "O":
                return
            board[r][c] = "M"
            for dr, dc in directions:
                newR, newC = r + dr, c + dc
                dfs(newR, newC)
        
        while q:
            r, c = q.popleft()
            if board[r][c] == "O":
                dfs(r, c)

        #Every O not marked is becoming an X
        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == "O":
                    board[r][c] = "X"
        

        #Unmarking the M
        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == "M":
                    board[r][c] = "O"
