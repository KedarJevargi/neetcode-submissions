class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        row = len(matrix)
        col = len(matrix[0])

        seen_row = set()
        seen_col = set()


        for i in range(row):
            for j in range(col):
                if matrix[i][j] == 0:
                    seen_row.add(i)
                    seen_col.add(j)

        for r in seen_row:
            for j in range(col):
                matrix[r][j] = 0

        for c in seen_col:
            for i in range(row):
                matrix[i][c] = 0