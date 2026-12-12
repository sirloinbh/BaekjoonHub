N = int(input())
score = list(map(int, input().split()))

fixed_score = []
max_num = max(score)

for num in score:
    fixed_score.append(num / max_num * 100)

print(sum(fixed_score) / len(fixed_score))