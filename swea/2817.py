T = int(input())
 
for tc in range(1, T+1):
    n,k= map(int, input().split())
    arr = list(map(int, input().split()))
     
    Count = 0
     
    def dfs(level, s):
        global Count
         
        if level == n:
            if s == k:
                Count += 1
            return
         
        dfs(level+1, s+arr[level])  
        dfs(level+1,s)           
     
    dfs(0, 0)
     
    print(f"#{tc} {Count}")