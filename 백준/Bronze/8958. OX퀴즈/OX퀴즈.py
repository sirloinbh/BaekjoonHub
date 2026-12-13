T = int(input())

for _ in range(T):
    test_case = input()
    total_score = 0
    score = 0

    for i in range(len(test_case)):
        if test_case[i] == "X":
            score = 0
        else:
            score += 1
            total_score += score
            
    print(total_score)
