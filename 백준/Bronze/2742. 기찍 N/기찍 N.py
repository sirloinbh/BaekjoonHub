import sys

N = int(sys.stdin.read())
print("\n".join([str(N - i) for i in range(N)]))