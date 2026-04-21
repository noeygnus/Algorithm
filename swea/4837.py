T = int(input())
for tc in range(1, T+1):
    n,k = map(int, input().split())
 
    card = [1,2,3,4,5,6,7,8,9,10,11,12]
    path = [0]*n
    Count = 0
 
    def dfs(start, level):
        global Count
        if level == n:
            if sum(path) == k:
                Count += 1
            return 
     
        for i in range(start, 12):
            path[level] = card[i]
            dfs(i+1, level+1)
    dfs(0,0)
    print(f'#{tc} {Count}')