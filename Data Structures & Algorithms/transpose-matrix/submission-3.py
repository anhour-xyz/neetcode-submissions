class Solution:
    def transpose(self, matrix: List[List[int]]) -> List[List[int]]:
        rows, cols = len(matrix), len(matrix[0])
        res = [[1 for _ in range(rows)] for _ in range(cols)]

        for c in range(cols):
            for r in range(rows):
                res[c][r] = matrix[r][c]
        return res