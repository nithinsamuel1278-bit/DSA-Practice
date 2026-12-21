class Solution:
    def surfaceArea(self, grid):
        n = len(grid)
        total = 0

        for i in range(n):
            for j in range(n):
                h = grid[i][j]
                if h > 0:
                    total += 2
                    total += 4 * h

                    if i > 0:
                        total -= 2 * min(h, grid[i - 1][j])
                    if j > 0:
                        total -= 2 * min(h, grid[i][j - 1])

        return total
