T = int(input())
for tc in range(1, T+1):
    N = int(input())
    bus = [list(map(int, input().split())) for _ in range(N)]
     
    P = int(input())
    bus_stops = [int(input()) for _ in range(P)]
     
    answer = []
    for stop in bus_stops:
        cnt = 0
        for start, end in bus:
            if start <= stop <= end:
                cnt += 1
        answer.append(cnt)
     
    print(f"#{tc}", *answer)