T = int(input())
for tc in range(1, T+1):
    N = int(input())
    arr = [list(map(int, input().split())) for _ in range(N)]
    visited = [0] * N  
    Min = 21e8
 
    def dfs(row, total):
        global Min
        if total >= Min: 
            return
        if row == N:
            Min = min(Min, total)
            return
        for j in range(N):
            if visited[j] == 0:
                visited[j] = 1
                dfs(row + 1, total + arr[row][j])
                visited[j] = 0
 
    dfs(0, 0)
    print(f'#{tc} {Min}')