T = int(input())
for tc in range(1, T+1):
    n = int(input())
    arr = [list(map(int, input().split())) for _ in range(n)]
 
    for i in range(1, n):
        arr[i][0] += arr[i-1][0]
 
    for j in range(1, n):
        arr[0][j] += arr[0][j-1]
 
    for i in range(1, n):
        for j in range(1, n):
            arr[i][j] += min(arr[i-1][j], arr[i][j-1])
 
    print(f"#{tc} {arr[n-1][n-1]}")
