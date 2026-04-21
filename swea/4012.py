T = int(input()) 
 
def cal_synergy(li):
    total = 0
    for i in range(len(li)):
        for j in range(i+1, len(li)):
            a, b = li[i], li[j]
            total += arr[a][b] + arr[b][a]
    return total
 
def get_synergy():
    A_list, B_list = [], []
    for i in range(n):
        if visited[i]:
            A_list.append(i)
        else:
            B_list.append(i)
    return cal_synergy(A_list), cal_synergy(B_list)
 
def recur(Count, prev):
    global min_ans
 
    if Count == n // 2:
        a_total, b_total = get_synergy()
        min_ans = min(min_ans, abs(a_total - b_total))
        return
 
    for food_number in range(prev + 1, n):
        if visited[food_number]:
            continue
 
        visited[food_number] = 1
        recur(Count + 1, food_number)  
        visited[food_number] = 0
 
for tc in range(1, T + 1):
    n = int(input())  
    arr = [list(map(int, input().split())) for _ in range(n)] 
 
    visited = [0] * n  
    min_ans = float('inf') 
    recur(0, 0) 
     
    print(f"#{tc} {min_ans}")