T = int(input())
  
for tc in range(1, T+1):
    a, b  = input().split()
    result = ''
  
    for i in b:
        num = int(i, 16) 
        binary = ''
  
        for j in range(4):
            binary = str(num % 2) + binary
            num //= 2
  
        result += binary
  
    print(f'#{tc} {result}')