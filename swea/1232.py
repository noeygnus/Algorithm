def abc(now):
    a = tree[now]
 
    if len(a) == 1:
        return float(a[0])
 
    num, left, right = a
    left = int(left)
    right = int(right)
 
    a = abc(left)
    b = abc(right)
 
    if num == '+':
        return a + b
    if num == '-':
        return a - b
    if num == '*':
        return a * b
    if num == '/':
        return a / b
 
 
for tc in range(1, 11):
 
    N = int(input())
    tree = {}
 
    for _ in range(N):
        data = input().split()
        tree[int(data[0])] = data[1:]
 
    answer = abc(1)
    print("#"+str(tc), int(answer))