class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        if grid[0][0] == 1:
            return -1
        row, col = len(grid), len(grid[0])
        distance = [[float("inf") for _ in range(col)] for _ in range(row)]
        distance[0][0] = 1
        queue = deque()
        queue.append([1, 0, 0])
        while queue:
            dist, i, j = queue.popleft()
            for x, y in [[1, 0], [-1, 0], [0, 1], [0, -1], [1, 1], [-1, -1], [-1, 1], [1, -1]]:
                new_i, new_j = x + i, y + j
                if new_i >= row or new_i < 0 or new_j >= col or new_j < 0:
                    continue
                if grid[new_i][new_j] == 1:
                    continue
                dist_travel = dist + 1
                if dist_travel < distance[new_i][new_j]:
                    distance[new_i][new_j] = dist_travel
                    queue.append([dist_travel, new_i, new_j])
        if distance[row-1][col-1] == float("inf"):
            return -1
        return distance[row-1][col-1]
