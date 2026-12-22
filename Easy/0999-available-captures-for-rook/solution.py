class Solution(object):
    def numRookCaptures(self,board):
        for i in range(8):
            for j in range(8):
                if board[i][j] == 'R':
                    row, col = i, j
        
        count = 0
        
        # Up
        for r in range(row - 1, -1, -1):
            if board[r][col] == 'B':
                break
            if board[r][col] == 'p':
                count += 1
                break
        
        # Down
        for r in range(row + 1, 8):
            if board[r][col] == 'B':
                break
            if board[r][col] == 'p':
                count += 1
                break
        
        # Left
        for c in range(col - 1, -1, -1):
            if board[row][c] == 'B':
                break
            if board[row][c] == 'p':
                count += 1
                break
        
        # Right
        for c in range(col + 1, 8):
            if board[row][c] == 'B':
                break
            if board[row][c] == 'p':
                count += 1
                break
        
        return count
            
