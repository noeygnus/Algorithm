import heapq
 
t = int(input())
 
for tc in range(1, t + 1):
 
    num = int(input())
    x = list(map(int, input().split()))
    y = list(map(int, input().split()))
    e = float(input())
 
    islands = list(zip(x, y))
    result = 0
    heap = []
    heapq.heappush(heap, (0, 0))
    visited = [0] * num
 
    while heap:
        cost, idx = heapq.heappop(heap)
        if visited[idx]:
            continue
        visited[idx] = 1
        result += cost
 
        for i in range(num):
            if visited[i] == 0:
                dx = islands[idx][0] - islands[i][0]
                dy = islands[idx][1] - islands[i][1]
                d = e * (dx*dx + dy*dy)
 
                heapq.heappush(heap, (d, i))
 
    ans = int(result + 0.5)
 
    print(f'#{tc} {ans}')