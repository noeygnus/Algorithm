def in_order(now):
    if now > N or arr[now] == '':
        return
 
    in_order(now * 2)        
    result.append(arr[now])   
    in_order(now * 2 + 1)   
 
 
for tc in range(1, 11):
    N = int(input())
 
    arr = [''] * (N + 1)
 
    for _ in range(N):
        a = input().split()
        node = int(a[0])  
        arr[node] = a[1]  
 
    result = []
    in_order(1)
 
    answer = ''
    for i in result:
        answer += i
 
    print(f"#{tc} {answer}")