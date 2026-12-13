class Solution:
    def luckyNumbers(self, matrix: list[list[int]]) -> list[int]:
        max_of_row_mins = max(min(row) for row in matrix)
        min_of_col_maxs = min(max(col) for col in zip(*matrix))
        
        if max_of_row_mins == min_of_col_maxs:
            return [max_of_row_mins]
        return []
        