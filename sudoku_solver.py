grid=[[5,3,0,0,7,0,0,0,0],[6,0,0,1,9,5,0,0,0],[0,9,8,0,0,0,0,6,0],[8,0,0,0,6,0,0,0,3],[4,0,0,8,0,3,0,0,1],[7,0,0,0,2,0,0,0,6],[0,6,0,0,0,0,2,8,0],[0,0,0,4,1,9,0,0,5],[0,0,0,0,8,0,0,7,9]]
def ok(r,c,v):
 return all(grid[r][i]!=v for i in range(9)) and all(grid[i][c]!=v for i in range(9)) and all(grid[r//3*3+i][c//3*3+j]!=v for i in range(3) for j in range(3))
def solve():
 for r in range(9):
  for c in range(9):
   if grid[r][c]==0:
    for v in range(1,10):
     if ok(r,c,v):
      grid[r][c]=v
      if solve(): return True
      grid[r][c]=0
    return False
 return True
solve()
for row in grid: print(row)