T = int(input())
for tc in range(1, T+1):
    lst = input()
    stack = []
    real = 1
 
    for i in lst:
        if i in '({' :
            stack.append(i)
        elif i in ')}':
            if len(stack) == 0:
                real = 0
                break
            top = stack.pop()
            if i == ')' and top != '(':
                real = 0
                break
            elif i == '}' and top != '{':
                real = 0
                break
            else : 
                real = 1
 
    if len(stack) != 0:
        real= 0
               
 
 
    print(f'#{tc} {real}')