def is_complete(n: int) -> str:
    nums = []
    plus_str = f"{n} = 1"
    for i in range(2, n):
        if n % i == 0:
            nums.append(i)
            plus_str += f" + {i}"

    if sum(nums) + 1 == n :
        return plus_str
    else:
        return f"{n} is NOT perfect."

while True:
    n = int(input())
    if n == -1:
        break
    print(is_complete(n))
