T = int(input())
for tc in range(1, T+1):
    n, m = map(int, input().split())
    v = list(map(int, input().split()))
 
    Max = -21e8
    Min = 21e8
     
    for i in range(len(v)-m+1):
        Sum = 0
        for j in range(m):
            Sum += v[i+j]
             
        if Sum > Max:
            Max = Sum
        if Sum < Min :
            Min = Sum
    print(f'#{tc} {Max-Min}')