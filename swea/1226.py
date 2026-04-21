from collections import deque
 
T = 10
for tc in range(1, T+1):
    tc = int(input())
    arr = [list(map(int, input())) for _ in range(16)]  
     
    visited = [[0]*16 for _ in range(16)] 
    q = deque()
 
    directy = [0, 0, 1, -1]  
    directx = [1, -1, 0, 0]
 
    for i in range(16):
        for j in range(16):
            if arr[i][j] == 2:   
                q.append((i, j))  
                visited[i][j] = 1 
                break
 
    def bfs():
        while q:
            b, a = q.popleft() 
            if arr[b][a] == 3: 
                return 1
 
            for d in range(4):
                dy = b + directy[d]
                dx = a + directx[d]
                if dy<0 or dx<0 or dy>= 16 or dx>=16  : continue
                if arr[dy][dx] != 1 and visited[dy][dx] == 0: 
                    visited[dy][dx] = 1  
                    q.append((dy, dx))  
 
        return 0 
 
 
    result = bfs()
    print(f"#{tc} {result}")