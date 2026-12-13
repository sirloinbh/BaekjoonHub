nums = list(map(int, input().split()))
cor_sum = 0
for num in nums:
    cor_sum += num ** 2
print(cor_sum % 10)