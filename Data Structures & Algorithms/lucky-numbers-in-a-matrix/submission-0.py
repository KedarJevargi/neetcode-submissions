class Solution:
    def luckyNumbers(self, matrix: List[List[int]]) -> List[int]:
        row = len(matrix)
        col = len(matrix[0])

        temp = [0] * col
        ans = []


        for j in range(col):
            max_val = -10000

            for i in range(row):
                max_val = max(max_val, matrix[i][j])

            temp[j] = max_val

        for i in range(row):
            min_val = [10000000, 0]

            for j in range(col):
                if matrix[i][j] < min_val[0]:
                    min_val[0] = matrix[i][j]
                    min_val[1] = j

            if min_val[0] == temp[min_val[1]]:
                ans.append(min_val[0])

        return ans