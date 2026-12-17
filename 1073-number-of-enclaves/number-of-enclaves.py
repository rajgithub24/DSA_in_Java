class Solution:
    def numEnclaves(self, grid: list[list[int]]) -> int:
        row, col = len(grid), len(grid[0])
        visited = [[0 for _ in range(col)] for _ in range(row)]
        queue = deque()
        for r in range(row):
            for c in range(col):
                if r==0 or c==0 or r>=row-1 or c>=col-1:
                    if grid[r][c] == 1:
                        queue.append((r, c))
                        visited[r][c] = 1
        while queue:
            i, j = queue.popleft()
            for x, y in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                new_i = i+x
                new_j = j+y
                if new_i < 0 or new_i >= row or new_j < 0 or new_j >= col:
                    continue
                if grid[new_i][new_j] == 0:
                    continue
                if grid[new_i][new_j] == 1 and visited[new_i][new_j] == 1:
                    continue
                queue.append((new_i, new_j))
                visited[new_i][new_j] = 1
        count = 0
        for r in range(row):
            for c in range(col):
                if grid[r][c] == 1 and visited[r][c] == 0:
                    count+= 1
        return count