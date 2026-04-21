from collections import deque
path = {
1:[0,1,2,3],
2:[2,3],
3:[0,1],
4:[0,3],
5:[0,2],
6:[1,2],
7:[1,3]
}
 
delta = [1,0,3,2]
 
T = int(input())
for tc in range(1, T+1):
    N, M, R, C, L = map(int, input().split())
    arr = [list(map(int, input().split())) for _ in range(N)]
 
    q = deque()
    visited = [[0] * M for _ in range(N)]
    directy = [0, 0, 1, -1]
    directx = [1, -1, 0, 0]
 
    def bfs(y, x, time):
        Count = 1  
        q = deque([(y, x, 1)]) 
        visited[y][x] = 1
 
        while q:
            b, a, sigan = q.popleft()
            if sigan >= time:
                break
 
            for d in range(4):
                if d not in path[arr[b][a]]: continue  
 
                dy = b + directy[d]
                dx = a + directx[d]
                if dy<0 or dx<0 or dy>=N or dx>=M : continue
 
                if arr[dy][dx] != 0 and visited[dy][dx] == 0 and delta[d] in path[arr[dy][dx]]:
                    q.append((dy, dx, sigan+1))
                    visited[dy][dx] = 1
                    Count += 1
 
        return Count
 
    result = bfs(R,C,L)
    print(f'#{tc} {result}')