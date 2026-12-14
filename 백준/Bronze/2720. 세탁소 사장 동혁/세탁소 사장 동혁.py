T = int(input())
coin = [25, 10, 5, 1]
result = [0]*4
for _ in range(T):
    C = int(input())
    for i in range(4):
        result[i] = C // coin[i]
        C = C % coin[i]
    print(*result)