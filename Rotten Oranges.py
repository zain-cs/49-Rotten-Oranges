#Implementation Of Rotten Oranges Algorithm in Python
from collections import deque

def oranges_rotting(grid):
    """
    BFS solution for Rotten Oranges.
    Time: O(m*n), Space: O(m*n)
    """
    rows, cols = len(grid), len(grid[0])
    queue = deque()
    fresh = 0

    # Step 1: Count fresh oranges & add rotten ones to queue
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2:
                queue.append((r, c, 0))  # (row, col, minute)
            elif grid[r][c] == 1:
                fresh += 1

    # Step 2: BFS to spread rotting
    minutes = 0
    directions = [(1,0), (-1,0), (0,1), (0,-1)]

    while queue:
        r, c, minutes = queue.popleft()
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                grid[nr][nc] = 2
                fresh -= 1
                queue.append((nr, nc, minutes + 1))

    # Step 3: Check if all fresh became rotten
    return minutes if fresh == 0 else -1
grid1 = [
  [2,1,1],
  [1,1,0],
  [0,1,1]
]
print(oranges_rotting(grid1))   # Output: 4

grid2 = [
  [2,1,1],
  [0,1,1],
  [1,0,1]
]
print(oranges_rotting(grid2))   # Output: -1 (impossible)

grid3 = [[0,2]]
print(oranges_rotting(grid3))   # Output: 0 (no fresh oranges)
