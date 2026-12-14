import math
N = int(input())

dots = [4]

for i in range(1, 16):
    dots.append((2 * math.sqrt(dots[i-1]) - 1) ** 2)

print(int(dots[N]))