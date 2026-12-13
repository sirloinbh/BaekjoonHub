word = input()
upper_word = word.upper()
sample_alphabet = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
sample_num = [0] * 26

for i, c in enumerate(sample_alphabet):
    sample_num[i] = upper_word.count(c)

max_num = max(sample_num)
result_word = ""
for i in range(26):
    if sample_num[i] == max_num:
        sample_num[i] = 1
    else : 
        sample_num[i] = 0
    result_word += sample_alphabet[i] * sample_num[i]

if len(result_word) <= 1:
    print(result_word)

else : 
    print("?")