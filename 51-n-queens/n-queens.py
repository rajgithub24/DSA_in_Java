class Solution:
    def solve(self, col, board, ans, leftrow, lowdiagonal, uppdiagonal, n):
        if col == n:
            ans.append(board[:])
            return
        for row in range(n):
            if leftrow[row] == 0 and lowdiagonal[row + col] == 0 and uppdiagonal[n - 1 + col - row] == 0:
                board[row] = board[row][:col] + "Q" + board[row][col+1:]
                leftrow[row] = 1
                lowdiagonal[row + col] = 1
                uppdiagonal[n-1 + col - row] = 1
                self.solve(col+1, board, ans, leftrow, lowdiagonal, uppdiagonal, n)
                board[row] = board[row][:col] + "." + board[row][col+1:]
                leftrow[row] = 0
                lowdiagonal[row + col] = 0
                uppdiagonal[n-1 + col - row] = 0
    def solveNQueens(self, n: int) -> list[list[str]]:
        ans  = []
        board = ["." * n for _ in range(n)]
        leftrow = [0]*n
        lowdiagonal = [0]* (2*n-1)
        uppdiagonal = [0]* (2*n-1)
        self.solve(0, board, ans, leftrow, lowdiagonal, uppdiagonal, n)
        return ans