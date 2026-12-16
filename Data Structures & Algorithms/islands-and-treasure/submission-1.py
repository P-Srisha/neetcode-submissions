class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        if not grid:
            return None

        rows, cols = len(grid), len(grid[0])
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

        q = collections.deque()

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    q.append((r, c))

        def bfs():
            dist = 0
            while q:
                dist += 1
                for _ in range(len(q)):
                    row, col = q.popleft()
                    for dr, dc in directions:
                        r, c = row + dr, col + dc
                        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] != 2147483647:
                            continue
                        grid[r][c] = dist
                        q.append((r, c))

        bfs()            