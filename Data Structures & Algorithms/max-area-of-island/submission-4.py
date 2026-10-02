class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

        q = collections.deque()

        maxA = 0
        def bfs(r, c):
            nonlocal maxA
            q.append((r, c))
            grid[r][c] = 0
            area = 1

            while q:
                row, col = q.popleft()

                for dr, dc in directions:
                    r, c = row + dr, col + dc
                    if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] == 0:
                        continue
                    q.append((r, c))
                    grid[r][c] = 0
                    area += 1
            maxA = max(maxA, area)
            

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    bfs(r, c)

        return maxA