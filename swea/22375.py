T = int(input())
for tc in range(1, T+1):
    a = int(input())
    before = list(map(int, input().split()))
    after = list(map(int, input().split()))
 
    Count = 0
    for i in range(a):
        if after[i] != before[i]:
            for j in range(i, len(before)):
                if before[j] == 0:
                    before[j] = 1
                else:
                    before[j] = 0
            Count += 1
 
    print(f'#{tc} {Count}')