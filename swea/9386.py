T = int(input())
 
for tc in range(1, T+1):
    n = int(input())
    v = list(map(int, input()))
 
    Max = 0
    Count = 0
    for i in v:
        if i == 1 :
            Count += 1
            if Count > Max:
                Max = Count
        else : 
            Count = 0
 
    print(f'#{tc} {Max}')