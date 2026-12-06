h,m = map(int, input().split())
c = int(input())
t1 = h * 60 + m
t2 = t1 + c
h2 = (t2 // 60) % 24
m2 = t2 % 60
print(h2,m2)