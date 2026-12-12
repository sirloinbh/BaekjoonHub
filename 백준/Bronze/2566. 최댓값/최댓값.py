board = [list(map(int, input().split())) for _ in range(9)]

max_value = 0
r1, c1 = (0,0)
for r in range(9):
    for c in range(9):
        if max_value <= board[r][c]:
            max_value = board[r][c]
            r1, c1 = r + 1, c + 1

print(max_value)
print(r1, c1)