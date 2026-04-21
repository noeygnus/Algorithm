T =int(input())
for tc in range(1, T+1):
    n = int(input())
    arr = [list(map(int, input().split())) for _ in range(n)]
     
 
    visited = [0] * n
    Min = 21e8
 
    def dfs(level, total):
        global Min
        if total >= Min: 
            return
 
        if level == n:
            Min = min(Min, total)
            return
 
        for i in range(n):
            if visited[i] == 0:
                visited[i] = 1
                dfs(level+1, total + arr[level][i])
                visited[i] = 0
 
    dfs(0, 0)
    print(f'#{tc} {Min}')