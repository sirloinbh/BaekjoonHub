def is_prime(n:int) -> int:
    if n == 1:
        return 0
    elif n == 2:
        return 1
    else:
        for i in range(2,n):
            if n % i == 0:
                return 0
        return 1

N = int(input())
nums = list(map(int, input().split()))

print(sum(is_prime(i) for i in nums))