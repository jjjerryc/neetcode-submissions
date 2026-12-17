class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        r_low, r_high = 0, len(matrix) - 1
        target_row = None
        c_low, c_high = 0, len(matrix[0]) - 1

        while r_low <= r_high:
            r_mid = (r_low + r_high)//2
            if matrix[r_mid][0] <= target <= matrix[r_mid][c_high]:
                target_row = r_mid
                break
            elif matrix[r_mid][0] > target:
                r_high = r_mid - 1
            else:
                r_low = r_mid + 1

        if target_row == None:
            return False

        while c_low <= c_high:
            c_mid = (c_low + c_high)//2
            if matrix[target_row][c_mid] == target:
                return True
            elif matrix[target_row][c_mid] > target:
                c_high = c_mid - 1
            else:
                c_low = c_mid + 1

        return False