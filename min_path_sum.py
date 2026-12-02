def min_path_sum(grid):
    rows, cols = len(grid), len(grid[0])
    for r in range(1, rows):
        grid[r][0] += grid[r-1][0]
    for c in range(1, cols):
        grid[0][c] += grid[0][c-1]
    for r in range(1, rows):
        for c in range(1, cols):
            grid[r][c] += min(grid[r-1][c], grid[r][c-1])
    return grid[-1][-1]

rows = int(input("Enter rows: "))
cols = int(input("Enter cols: "))
grid = [list(map(int, input().split())) for _ in range(rows)]
print(min_path_sum(grid))
