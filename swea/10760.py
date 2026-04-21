T = int(input())
for tc in range(1, T+1):
    n,m = map(int, input().split())
    arr = [list(map(int, input().split())) for _ in range(n)]
 
    directy = [-1,-1,0,1,1,1,0,-1]
    directx = [0,1,1,1,0,-1,-1,-1]
 
 
    total  = 0
    for y in range(n):
        for x in range(m):
            Count = 0
            for i in range(8):
                di = directy[i] + y
                dj = directx[i] + x
                if 0 <= di < n and 0 <= dj < m:
                    if arr[di][dj] < arr[y][x]:
                        Count += 1
            if Count >= 4:
                total += 1
 
    print(f'#{tc} {total}')
                                    