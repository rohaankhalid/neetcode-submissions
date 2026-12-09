class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return None

        visit = set()
        islands = 0
        directions = [[1,0], [0,1], [-1,0], [0,-1]]
        ROWS, COLS = len(grid), len(grid[0])

        def bfs(r, c):
            q = collections.deque()
            visit.add((r, c))
            q.append((r, c))

            while q:
                row, col = q.popleft()
                for dr, dc in directions:
                    r, c = row + dr, col + dc

                    if (r >= 0 and c >= 0 and
                        r < ROWS and c < COLS and
                        (r, c) not in visit and
                        grid[r][c] == "1"):
                        visit.add((r, c))
                        q.append((r, c))
                

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1" and (r,c) not in visit:
                    bfs(r, c)
                    islands += 1

        return islands