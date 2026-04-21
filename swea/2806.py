T = int(input())
 
def dfs(row):
    global Count
     
    if row == N:
        Count += 1
        return
     
    for i in range(N):
        if col[i] == 0 and a[row+i] == 0 and b[row-i+N] == 0:
            col[i] = 1
            a[row+i] = 1
            b[row-i+N] = 1
             
            dfs(row+1)
             
            col[i] = 0
            a[row+i] = 0
            b[row-i+N] = 0
 
 
for tc in range(1, T+1):
    N = int(input())
     
    col = [0]*N
    a = [0]*(2*N)
    b = [0]*(2*N)
     
    Count = 0
     
    dfs(0)
     
    print(f"#{tc} {Count}")