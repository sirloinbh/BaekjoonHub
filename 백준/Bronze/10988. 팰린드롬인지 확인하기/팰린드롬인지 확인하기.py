word = input()
pal = 1
for i in range(len(word)):
    if word[i] != word[len(word) - i -1]:
        pal = 0

print(pal)