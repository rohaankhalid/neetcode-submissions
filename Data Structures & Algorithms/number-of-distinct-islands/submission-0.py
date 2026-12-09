class Solution:
    def numDistinctIslands(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        seen = set()

        def dfs(r, c):
            if (r < 0 or c < 0 or
                r >= ROWS or c >= COLS or
                (r, c) in seen or grid[r][c] == 0):
                return

            seen.add((r, c))
            currIsland.add((r - rowOrigin, c - colOrigin))

            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)

        uniqueIslands = set()
        for r in range(ROWS):
            for c in range(COLS):
                currIsland = set()
                rowOrigin = r
                colOrigin = c
                dfs(r, c)

                if currIsland:
                    uniqueIslands.add(frozenset(currIsland))

        return len(uniqueIslands)