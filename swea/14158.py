T = int(input())
 
for tc in range(1, T+1):
    N = int(input())
 
    arr = []
    last = 0
    Count = 0
 
    for _ in range(N):
        a,b = map(int, input().split())
        arr.append((b, a)) 
 
    arr.sort()
    for b, a in arr:
        if a >= last:
            Count += 1
            last = b
 
    print(f'#{tc} {Count}')