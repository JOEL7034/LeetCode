class Solution:
    def findPeakGrid(self, mat: list[list[int]]) -> list[int]:
        if not mat or not mat[0]:
            return [-1, -1]

        rows, cols = len(mat), len(mat[0])
        r, c = 0, 0
        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))

        while True:
            best_r, best_c = r, c
            best_val = mat[r][c]

            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and mat[nr][nc] > best_val:
                    best_val = mat[nr][nc]
                    best_r, best_c = nr, nc

            if (best_r, best_c) == (r, c):
                return [r, c]

            r, c = best_r, best_c

            