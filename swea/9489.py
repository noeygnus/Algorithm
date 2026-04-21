T = int(input())
for tc in range(1, T+1):
    n, m = map(int, input().split())
    arr = [list(map(int, input().split())) for _ in range(n)]
 
    Max = 0
 
    for i in range(n):
        for j in range(m):
            if arr[i][j] == 1:
                Count = 1
                for k in range(i+1, n):
                    if arr[k][j] == 1:
                        Count += 1
                    else:
                        break
                if Count >= 2 and Count > Max:
                    Max = Count
 
    for i in range(n):
        for j in range(m):
            if arr[i][j] == 1:
                Count = 1
                for k in range(j+1, m):
                    if arr[i][k] == 1:
                        Count += 1
                    else:
                        break
                if Count >= 2 and Count > Max:
                    Max = Count
 
    print(f"#{tc} {Max}")