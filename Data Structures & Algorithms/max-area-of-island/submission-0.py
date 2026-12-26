class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        max_area = 0
        rows, cols = len(grid), len(grid[0])

        def dfs_area(r, c):
            if not (0 <= r < rows and 0 <= c < cols):
                return 0
            
            if grid[r][c] == 0:
                return 0

            grid[r][c] = 0

            area = 1 + dfs_area(r+1, c) + dfs_area(r-1, c) + dfs_area(r, c+1) + dfs_area(r, c-1)

            return area

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    current_area = dfs_area(i, j)
                    max_area = max(max_area, current_area)

        return max_area