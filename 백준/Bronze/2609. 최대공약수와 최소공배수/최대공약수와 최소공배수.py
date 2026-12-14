N, M = map(int, input().split())
max_nums =[]
min_nums = []

for i in range(1, min(N, M) +1) :
    if N % i == 0  and M % i == 0:
        max_nums.append(i)

for j in range(max(N, M), N * M +1, max(N, M)) :
    if j % N == 0  and j % M == 0:
        min_nums.append(j)

print(max(max_nums))
print(min(min_nums))
