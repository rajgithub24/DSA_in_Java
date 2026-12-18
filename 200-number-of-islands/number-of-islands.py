class Solution:
    def bfs(self, i, j, visited, grid, row, col):
        queue = deque()
        queue.append((i, j))
        visited[i][j] = 1
        while queue:
            x, y = queue.popleft()
            for xx, yy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                new_i, new_j = x + xx, y + yy
                if new_i < 0 or new_i >= row or new_j < 0 or new_j >= col:
                    continue
                if grid[new_i][new_j] == "0":
                    continue
                if visited[new_i][new_j] == 1:
                    continue
                queue.append((new_i, new_j))
                visited[new_i][new_j] = 1
    def numIslands(self, grid: List[List[str]]) -> int:
        row, col = len(grid), len(grid[0])
        count = 0
        visited = [[0 for _ in range(col)] for _ in range(row)]
        for r in range(row):
            for c in range(col):
                if grid[r][c] == "1" and visited[r][c] ==0:
                    count+= 1
                    self.bfs(r, c, visited, grid, row, col)
        return count