def is_prime(n:int) -> bool:
    if n == 1:
        return False
    elif n == 2:
        return True
    else:
        for i in range(2,n):
            if n % i == 0:
                return False
        return True

N = int(input())
M = int(input())
prime_nums =[]
for i in range(N, M + 1):
    if is_prime(i):
        prime_nums.append(i)
if len(prime_nums):
    print(sum(prime_nums))
    print(min(prime_nums))
else: 
    print(-1)