import sys

pieces = list(map(int, sys.stdin.readline().split()))

samples = [1, 1, 2, 2, 2, 8]
results = []
for i in range(len(pieces)):
    results.append(samples[i] - pieces[i])

print(*results)