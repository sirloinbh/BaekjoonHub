nums = [0] * 10
for i in range(10):
    num = int(input())
    nums[i] = num % 42

nums_set = set(nums)
print(len(nums_set))