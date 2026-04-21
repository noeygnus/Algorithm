T = int(input())
for t in range(1, T + 1):
    n, m = map(int, input().split())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
     
    if n > m:
        a, b = b, a
        n, m = m, n
     
    max_sum = -21e8
     
    for start in range(m - n + 1):  
        s = 0
        for i in range(n):
            s += a[i] * b[start + i]
        if s > max_sum:
            max_sum = s
     
    print(f"#{t} {max_sum}")