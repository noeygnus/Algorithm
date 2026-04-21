T = int(input())
for tc in range(1,T+1):
    Max=-21e8
    n = int(input())
    lst = list(map(int, input().split()))
 
    for i in range(n-1):
        cnt = 0
        for j in range(i+1, n):
            if lst[i] > lst[j]:
                cnt +=1
            if cnt > Max:
                Max = cnt
 
    print(f'#{tc} {Max}')