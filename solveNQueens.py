def solveNQueens(n):
    res=[]
    def dfs(queens,row,cols,diag1,diag2):
        if row==n:
            res.append(queens)
            return
        for c in range(n):
            if c in cols or row+c in diag1 or row-c in diag2: continue
            dfs(queens+[c], row+1, cols|{c}, diag1|{row+c}, diag2|{row-c})
    dfs([],0,set(),set(),set())
    return res

n=int(input())
solutions=solveNQueens(n)
print(f"Total solutions: {len(solutions)}")
