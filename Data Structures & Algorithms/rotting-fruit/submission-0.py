from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        
        rows, cols = len(grid), len(grid[0])
        q = deque()
        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))
        counter = 0
        fresh = 0

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 2:
                    q.append((i, j))
                if grid[i][j] == 1:
                    fresh += 1    

        while q and fresh > 0:
            q_len = len(q)
            counter += 1

            for i in range(q_len):
                r, c = q.popleft()                
                for dr, dc in directions:
                    if not (0 <= r + dr < rows and 0 <= c + dc < cols):
                        continue
                    if grid[r + dr][c + dc] == 1:
                        grid[r + dr][c + dc] = 2
                        fresh -= 1
                        q.append((r + dr, c + dc))

        if fresh != 0:
            return -1

        return counter
