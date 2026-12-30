class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:

        w_len = len(word) - 1
        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))
        board_r, board_c = len(board), len(board[0])

        def backtracking(r, c, idx):
            if board[r][c] == word[idx] and (r, c) not in path:
                if idx == w_len:
                    return True
                else:
                    path.add((r, c))
            else:
                return

            for dr, dc in directions:
                if 0 <= r + dr < board_r and 0 <= c + dc < board_c:
                    if backtracking(r+dr, c+dc, idx+1): return True
            path.remove((r, c))

        for i in range(board_r):
            for j in range(board_c):
                path = set()
                if backtracking(i, j, 0):
                    return True

        return False