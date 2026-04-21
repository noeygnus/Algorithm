from heapq import heappop, heappush
 
dy = [-1, 1, 0, 0]
dx = [0, 0, 1, -1]
 
def dijkstra():
    pq = [(0, 0, 0)]  
    dists = [[float('inf')] * N for _ in range(N)]
    dists[0][0] = 0
 
    while pq:
        dist, y, x = heappop(pq)
 
        if y == N-1 and x == N-1:
            return dist
 
        for i in range(4):
            ny = y + dy[i]
            nx = x + dx[i]
 
            if ny < 0 or ny >= N or nx < 0 or nx >= N:
                continue
 
            new_dist = dist + graph[ny][nx]
            if dists[ny][nx] <= new_dist:
                continue
 
            dists[ny][nx] = new_dist
            heappush(pq, (new_dist, ny, nx))
 
    return dists[N-1][N-1] 
 
T = int(input())
for tc in range(1, T+1):
    N = int(input())
    graph = [list(map(int, input().strip())) for _ in range(N)]
 
    result = dijkstra()
    print(f'#{tc} {result}')