T = int(input())
for tc in range(1, T+1):
    n,m = map(int, input().split())
    arr = [list(map(int, input().split())) for _ in range(n)]
    Max = -21e8
    for i in range(n-m+1):
        for j in range(n-m+1):
            total = 0
            for x in range(i, i+m):
                for y in range(j, j+m):
                    total += arr[x][y]
            Max = max(Max, total)
    print(f"#{tc} {Max}")