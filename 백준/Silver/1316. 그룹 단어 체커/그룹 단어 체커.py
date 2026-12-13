N = int(input())
group_word = N
alpha = "abcdefghijklmnopqrstuvwxyz"

for _ in range(N):
    word = input()
    for i in range(1, len(word)):
        if word[i] == word[i - 1]:
            word = word.replace(word[i-1], "?", 1)
    for c in alpha:
        if word.count(c) >= 2:
            group_word -= 1
            break

print(group_word)