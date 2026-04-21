T = int(input())
 
for tc in range(1, T + 1):
    N, M = map(int, input().split())
    arr = [input().strip() for _ in range(N)]
    ans = 0
 
    # 가로 검사
    for i in range(N):
        for j in range(N - M + 1):
            word = arr[i][j:j+M]
            if word == word[::-1]:
                ans = word
                break
        if ans:
            break
 
    if not ans:
        for j in range(N):
            for i in range(N - M + 1):
                word = ""
                for k in range(M):
                    word += arr[i+k][j]
                if word == word[::-1]:
                    ans = word
                    break
            if ans:
                break
 
    print(f"#{tc} {ans}")