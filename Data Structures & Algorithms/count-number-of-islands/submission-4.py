class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        count = 0
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        rows = len(grid)
        cols = len(grid[0])
        seen = set()

        def dfs(r, c):
            if not (0 <= r < rows and 0 <= c < cols):
                return
            
            if (r, c) in seen or grid[r][c] == "0":
                return 

            seen.add((r, c))

            for dr, dc in directions:
                dfs(r + dr, c + dc)

        for i in range(rows):
            for j in range(cols):
                if (i, j) not in seen and grid[i][j] == "1":
                    count += 1
                    dfs(i, j)

        return count