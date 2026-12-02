def num_islands(grid):
    if not grid:
        return 0
    rows, cols = len(grid), len(grid[0])
    
    def dfs(r, c):
        if r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] == 0:
            return
        grid[r][c] = 0
        dfs(r+1,c); dfs(r-1,c); dfs(r,c+1); dfs(r,c-1)
    
    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1:
                dfs(r,c)
                count += 1
    return count

rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))
grid = []
print("Enter the grid row by row (1 for land, 0 for water):")
for _ in range(rows):
    grid.append(list(map(int, input().split())))
print(num_islands(grid))
