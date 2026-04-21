T = int(input())
for tc in range(1, T+1):
    n = int(input())
    arr = [list(map(int, input().split())) for _ in range(n)]
 
    Max = -21e8
    Min = 21e8
 
    for i in range(n):
        for j in range(n):
 
            total = 0
 
            for k in range(n):
                total += arr[i][k]
            for k in range(n):
                total += arr[k][j]
            total -= arr[i][j]
 
            if total > Max:
                Max = total
            if total < Min:
                Min = total
 
    print(f'#{tc} {Max - Min}')