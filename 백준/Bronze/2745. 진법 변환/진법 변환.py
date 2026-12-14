N, B = input().split()
C = list("0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ")
N = N[::-1]

total = 0
power_num = 0
for c in N :
    for i in range(len(C)):
        if C[i] == c :
            total += i * (int(B) ** power_num) 
    power_num += 1

print(total)