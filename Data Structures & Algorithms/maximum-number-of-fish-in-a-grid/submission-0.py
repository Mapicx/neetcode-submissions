class Solution:
    def findMaxFish(self, grid: List[List[int]]) -> int:
        maxfish = float("-inf")
        ROWS, COLS = len(grid), len(grid[0])
        visited = set()
        def dfs(r, c, visited):
            if (
                r < 0 
                or r >= ROWS
                or c < 0
                or c >= COLS
                or grid[r][c] == 0
                or (r, c) in visited
            ):
                return 0
            visited.add((r, c))
            directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
            for dr, dc in directions:
                grid[r][c] += dfs(r + dr, c + dc, visited)
            return grid[r][c]
        
        for r in range(ROWS):
            for c in range(COLS):
                maxfish = max(maxfish, dfs(r, c, visited))
        return maxfish
