T = int(input())
for tc in range(1, T + 1):
    N, M = map(int, input().split()) #n은 컨테이너수 m은 트럭수
    container = list(map(int, input().split())) #화물의 무게
    truck = list(map(int, input().split())) #트럭 적재용량
 
    container.sort(reverse=True)
    truck.sort(reverse=True)
 
    i = j = 0
    weight = 0
 
    while i < N and j < M:
        if container[i] <= truck[j]:
            weight += container[i]
            i += 1
            j += 1
        else:
            i += 1
 
    print(f'#{tc} {weight}')