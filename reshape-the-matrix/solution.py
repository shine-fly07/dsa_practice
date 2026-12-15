class Solution:
    def matrixReshape(self, mat: list[list[int]], r: int, c: int) -> list[list[int]]:
        m, n = len(mat), len(mat[0])
        
        # Check if reshape is legal
        if m * n != r * c:
            return mat
        
        res = [[0] * c for _ in range(r)]
        
        for i in range(m * n):
            res[i // c][i % c] = mat[i // n][i % n]
            
        return res