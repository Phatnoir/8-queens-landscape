def solve(row=0, cols=set(), d1=set(), d2=set(), path=[]):
    if row == 8: 
        return path
    for col in range(8):
        if col not in cols and row-col not in d1 and row+col not in d2:
            res = solve(row+1, cols|{col}, d1|{row-col}, d2|{row+col}, path+[col])
            if res: 
                return res

print(solve())