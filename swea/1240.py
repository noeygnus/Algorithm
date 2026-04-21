T = int(input())
 
nums = {
    "0001101":0, "0011001":1, "0010011":2, "0111101":3,
    "0100011":4, "0110001":5, "0101111":6, "0111011":7,
    "0110111":8, "0001011":9
}
 
for tc in range(1, T+1):
 
    n, m = map(int, input().split())
    arr = [input() for _ in range(n)]
 
    code_line = ''
 
    for row in arr:  
        for j in range(m-1, -1, -1):  
            if row[j] == '1' and j >= 55:
                start = j - 55
                code_line = row[start:j+1]
                break
        if code_line != '':
            break
 
    if code_line == "":
        print("#"+str(tc), 0)
        continue
 
    numbers = []
 
    for k in range(8):
        part = code_line[k*7:(k+1)*7]
        numbers.append(nums[part])
 
    odd = numbers[0] + numbers[2] + numbers[4] + numbers[6]
    even = numbers[1] + numbers[3] + numbers[5] + numbers[7]
 
    if (odd*3 + even) % 10 == 0:
        print("#"+str(tc), sum(numbers))
    else:
        print("#"+str(tc), 0)