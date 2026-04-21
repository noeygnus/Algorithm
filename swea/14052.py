from collections import deque
T = int(input())
for tc in range(1, T+1):
    N = int(input())
    arr = [list(map(int, input())) for _ in range(N)]
 
    q = deque()
    visited = [[0]*N for _ in range(N)]
    directy = [0,0,1,-1]
    directx = [1,-1,0,0]
 
    def bfs(y,x):
         
        while q:
            b,a,size = q.popleft()
            size += 1
 
            for d in range(4):
                dy = b + directy[d]
                dx = a + directx[d]
                if dy<0 or dx<0 or dx>=N or dy>=N : continue
                if arr[dy][dx] == 0 and visited[dy][dx] == 0:
                    q.append((dy,dx,size))
                    visited[dy][dx] = 1
                if arr[dy][dx] == 3:
                    return size 
        return 0
 
    for i in range(N):
        for j in range(N):
            if arr[i][j] == 2:
                visited[i][j] =1 
                q.append((i,j,-1))
                Size = bfs(i,j)
 
    print(f'#{tc} {Size}')