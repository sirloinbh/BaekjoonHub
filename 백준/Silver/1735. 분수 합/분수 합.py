a1, b1 = map(int, input().split())
a2, b2 = map(int, input().split())

a3 = a1 * b2 + a2 * b1
b3 = b1 * b2

ori_a3, ori_b3 = a3, b3

while b3:
    a3, b3 = b3, a3 % b3

gcd = a3

print(ori_a3 // gcd, ori_b3 // gcd)