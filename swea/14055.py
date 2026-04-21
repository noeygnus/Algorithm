from collections import deque
 
T = int(input())
for tc in range(1, T+1):
    V,E = map(int,input().split())
    graph = [[] for _ in range(V+1)]
    for _ in range(E):
        a,b = map(int,input().split())
        graph[a].append(b)
        graph[b].append(a)
    s,g = map(int, input().split())
 
    q = deque()
    q.append((s,0))
    visited = [0] * (V+1)
    visited[s] = 1
    ans  = 0
 
    while q:
        now, Count = q.popleft()
        if now == g :
            ans = Count
            break
 
        for i in graph[now]:
            if visited[i] == 0:
                visited[i] = 1
                q.append((i, Count+1))
             
    print(f'#{tc} {ans}')