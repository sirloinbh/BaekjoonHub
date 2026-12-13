total_time = 0
total_score = 0
score_board = {"A+": 4.5, "A0": 4, "B+": 3.5, "B0": 3.0, "C+": 2.5, "C0": 2.0, "D+": 1.5, "D0": 1.0,"F": 0,}

for _ in range(20):
    subject, time, score = input().split()
    if score != "P":
        total_time += float(time)
        total_score += score_board[score] * float(time)

print(total_score / total_time)