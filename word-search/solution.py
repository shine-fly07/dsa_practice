from collections import Counter


class Solution:

  def exist(self, board: list[list[str]], word: str) -> bool:
    rows, cols = len(board), len(board[0])

    # Pruning 1: Word is longer than total cells in the board
    if len(word) > rows * cols:
      return False

    # Pruning 2: Frequency check (does the board even have enough letters?)
    board_count = Counter(char for row in board for char in row)
    word_count = Counter(word)
    for char, needed in word_count.items():
      if board_count[char] < needed:
        return False

    # Pruning 3: Reverse the word if its end is rarer on the board than its start
    # This drastically cuts down the number of starting DFS calls
    if board_count[word[0]] > board_count[word[-1]]:
      word = word[::-1]

    def dfs(r: int, c: int, index: int) -> bool:
      # Base case: entire word matched
      if index == len(word):
        return True

      # Boundary and character match check
      if (
          r < 0
          or r >= rows
          or c < 0
          or c >= cols
          or board[r][c] != word[index]
      ):
        return False

      # Mark cell as visited in-place
      temp = board[r][c]
      board[r][c] = "#"

      # Explore 4 directions
      found = (
          dfs(r + 1, c, index + 1)
          or dfs(r - 1, c, index + 1)
          or dfs(r, c + 1, index + 1)
          or dfs(r, c - 1, index + 1)
      )

      # Restore cell (backtrack)
      board[r][c] = temp
      return found

    for r in range(rows):
      for c in range(cols):
        if board[r][c] == word[0] and dfs(r, c, 0):
          return True

    return False