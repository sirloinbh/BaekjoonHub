N = int(input())

bee = [1, 2]
for i in range(1,20000):
    bee.append(bee[i] + i*6)
    if bee[i-1] <= N < bee[i]:
        print(i)