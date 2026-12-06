h,m = map(int, input().split())
if m >= 45 :
    m = m - 45
elif h > 0 :
    h= h-1
    m= 60 + m - 45
else :
    h = 23
    m= 60 + m - 45

print(h,m)