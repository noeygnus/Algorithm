T = int(input())
for tc in range(1, T+1):
    N = int(input())
 
    arr = [list(input()) for _ in range(N)]
    Q = int(input())
    com = []
    result = []
 
    for _ in range(Q):
        data = input().split()
        cmd = list(data[1])
        com.append(cmd)
 
    for i in range(N):
        for j in range(N):
            if arr[i][j] == 'X':
                si, sj = i, j
            elif arr[i][j] == 'Y':
                ei, ej = i, j
 
    directy = [-1,0,1,0]
    directx = [0,1,0,-1]
 
    for cmd in com:
        y, x = si, sj
        d = 0
 
        for c in cmd:
            if c == 'L':
                d = (d-1)%4
            elif c == 'R':
                d = (d+1)%4
            else:
                ny = y + directy[d]
                nx = x + directx[d]
 
                if 0 <= ny < N and 0 <= nx < N and arr[ny][nx] != 'T':
                    y, x = ny, nx
 
        result.append(1 if (y, x) == (ei, ej) else 0)
 
    print(f'#{tc}', *result)