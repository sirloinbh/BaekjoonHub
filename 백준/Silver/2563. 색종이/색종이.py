N = int(input())
board = [[0]*100 for _ in range(100)]
for i in range(N):
    x, y = map(int, input().split())
    for r in range(x, x + 10):
        for c in range(y, y + 10):
            board[r][c] = 1

sum = 0
for r in range(100):
    for c in range(100):
        sum += board[r][c]
print(sum)