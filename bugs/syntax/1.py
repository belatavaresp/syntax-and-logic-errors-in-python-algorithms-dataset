def dfs(grid, i, j):
    if (i < 0 or i >= len(grid)) or (j < 0 or len(grid[0])):
        return
    if grid[i][j] != '1':
        return
    grid[i][j] = '0'
    dfs(grid, i+1, j)
    dfs(grid, i-1, j)
    dfs(grid, i, j+1)
    dfs(grid, i, j-1)
