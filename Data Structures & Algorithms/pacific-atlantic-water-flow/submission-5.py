class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS, COLS = len(heights), len(heights[0])
        directions = [[1, 0], [0, 1], [-1, 0], [0, -1]]

        #Pacific
        q = deque()
        pacific = set()
        for c in range(COLS):
            q.append((0, c))
            pacific.add((0, c))
        for r in range(ROWS):
            q.append((r, 0))
            pacific.add((r, 0))
        #Pacific BFS
        while q:
            n = len(q)
            for i in range(n):
                r, c = q.popleft()
                for dr, dc in directions:
                    newR, newC = r + dr, dc + c
                    if newR >= 0 and newC >= 0 and newR < ROWS and newC < COLS and (newR, newC) not in pacific and heights[newR][newC] >= heights[r][c]:
                        q.append((newR, newC))
                        pacific.add((newR, newC))

        #Atlantic
        q = deque()
        atlantic = set()
        for c in range(COLS):
            q.append((ROWS - 1, c))
            atlantic.add((ROWS - 1, c))
        for r in range(ROWS):
            q.append((r, COLS - 1))
            atlantic.add((r, COLS - 1))
        #Atlantic BFS
        while q:
            n = len(q)
            for i in range(n):
                r, c = q.popleft()
                for dr, dc in directions:
                    newR, newC = r + dr, dc + c
                    if newR >= 0 and newC >= 0 and newR < ROWS and newC < COLS and (newR, newC) not in atlantic and heights[newR][newC] >= heights[r][c]:
                        q.append((newR, newC))
                        atlantic.add((newR, newC))



        #Resulting answer
        bothOceans = []
        for r, c in pacific:
            if (r, c) in atlantic:
                bothOceans.append([r,c])
        return bothOceans

        

                
