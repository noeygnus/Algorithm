T = int(input())
for tc in range(1, T+1):
    n = int(input())
    lst = [[0]*n for _ in range(n)]
    lst[0][0]=1
 
    for i in range(1,n):
        for j in range(0,i+1):
            if j == 0 :
                lst[i][j] = lst[i-1][j]
            else:
                lst[i][j] = lst[i-1][j-1] + lst[i-1][j]
    print(f'#{tc}')
    for i in range(n):
        for j in range(i+1):
            print(lst[i][j],end=' ')
        print()