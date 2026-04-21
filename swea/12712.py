T = int(input())
 
for test_case in range(1, T + 1):
    N, M = map(int, input().split())
    arr = [list(map(int, input().split())) for _ in range(N)]
 
    plus = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    cross = [(-1, -1), (-1, 1), (1, -1), (1, 1)]
 
    max_kill = 0
 
    for i in range(N):
        for j in range(N):
            for shape in (plus, cross):
                total = arr[i][j]
 
                for dx, dy in shape:
                    for k in range(1, M):
                        ni = i + dx * k
                        nj = j + dy * k
 
                        if 0 <= ni < N and 0 <= nj < N:
                            total += arr[ni][nj]
 
                if total > max_kill:
                    max_kill = total
 
    print("#{} {}".format(test_case, max_kill))
