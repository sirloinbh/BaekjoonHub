N, M = map(int, input().split())
A = [list(map(int, input().split())) for _ in range(N)]
B = [list(map(int, input().split())) for _ in range(N)]
C = [[0]*M for _ in range(N)]

for r in range(N):
    for c in range(M):
        C[r][c] = A[r][c] + B[r][c]
for r2 in range(N):
    print(*C[r2])