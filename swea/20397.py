T = int(input())
for tc in range(1, T+1):
    N, M = map(int, input().split())
    arr = list(map(int, input().split()))
 
    for _ in range(M):
        i, j = map(int, input().split())
 
        for q in range(1, j+1):
            if i-q-1 < 0 or i+q-1 >= N:
                break
 
            if arr[i-q-1] == arr[i+q-1]:
                if arr[i-q-1] == 1:
                    arr[i-q-1] = 0
                    arr[i+q-1] = 0
                else:
                    arr[i-q-1] = 1
                    arr[i+q-1] = 1
            # 다르면 그대로 두고 다음 쌍으로 넘어감 (continue 필요 없음)
 
    print(f'#{tc}', *arr)