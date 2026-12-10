from collections import deque

class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:

        n = len(grid)

        # Starting or ending cell is blocked
        if grid[0][0] == 1 or grid[n-1][n-1] == 1:
            return -1

        # All 8 directions
        directions = [
            (-1, 0),   # Up
            (1, 0),    # Down
            (0, -1),   # Left
            (0, 1),    # Right
            (-1, -1),  # Top-left
            (-1, 1),   # Top-right
            (1, -1),   # Bottom-left
            (1, 1)     # Bottom-right
        ]

        queue = deque([(0, 0, 1)])

        # Mark starting cell visited
        grid[0][0] = 1

        while queue:

            r, c, distance = queue.popleft()

            # Reached destination
            if r == n - 1 and c == n - 1:
                return distance

            for dr, dc in directions:

                nr = r + dr
                nc = c + dc

                if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] == 0:

                    grid[nr][nc] = 1

                    queue.append((nr, nc, distance + 1))

        return -1