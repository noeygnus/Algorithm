from collections import deque
   
T = int(input())
out = []
for test_case in range(1,T+1):
    oven = deque()
    n, m = map(int, input().split())
    lst = list(map(int, input().split()))
   
    for i in range(len(lst)):
        lst[i] = [lst[i],i+1]
   
    for i in range(n):
        if i >= len(lst):
            break
        oven.append(lst.pop(0))
   
    while len(oven) > 1:
        takeout = oven.popleft()
        if takeout[0]//2 == 0:
            if lst:
                oven.append(lst.pop(0))
        else:
            takeout[0] = takeout[0]//2
            oven.append(takeout)
   
    out.append(f"#{test_case} {oven[0][1]}")
   
print('\n'.join(out))