T = int(input())
for t in range(1, T+1):
    n = int(input())
    arr = set()
    i = 1
     
    while True:
        num = n * i
        for c in str(num):
            arr.add(c)  
        if len(arr) == 10:  
            print(f"#{t} {num}")
            break
        i += 1