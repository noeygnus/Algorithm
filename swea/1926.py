n = int(input())
 
for i in range(1, n+1):
    num = str(i)
    clap = 0
    for j in num:
        if j in '369':
            clap += 1
 
    if clap > 0:
        print('-' * clap, end=' ')
    else:
        print(i, end=' ')