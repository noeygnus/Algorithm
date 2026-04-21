from collections import deque
T = int(input())
for tc in range(1, T+1):
    n = int(input())
    arr = [list(map(int, input().strip())) for _ in range(n)]
    q = deque()
    visited = [[0]*n for _ in range(n)]
     
    directy = [0,0,1,-1]
    directx = [1,-1,0,0]
    ans = 0
 
    def bfs(y,x):
        while q:
            b,a = q.popleft()
            if arr[b][a] == 3:
                return 1
             
            for d in range(4):
                dy = b + directy[d]
                dx = a+ directx[d]
                if dy<0 or dx<0 or dy>=n or dx>=n : continue
                if arr[dy][dx] != 1 and visited[dy][dx] == 0:
                    q.append((dy,dx))
                    visited[dy][dx] = 1 
        return 0
             
    for i in range(n):
        for j in range(n):
            if arr[i][j] == 2:
                q.append((i,j))
                visited[i][j] = 1
                ans = bfs(i,j)
         
 
    print(f'#{tc} {ans}')