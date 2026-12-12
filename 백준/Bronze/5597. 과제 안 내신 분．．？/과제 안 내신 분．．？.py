student_num = [0]*30 
for _ in range(28):
    a = int(input())
    student_num[a-1] = a
for i in range(30):
    if student_num[i] == 0:
        print(i+1)
