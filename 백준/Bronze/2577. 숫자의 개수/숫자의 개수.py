A = int(input())
B = int(input())
C = int(input())

product_num = A * B * C

for i in range(10):
    print(str(product_num).count(str(i)))