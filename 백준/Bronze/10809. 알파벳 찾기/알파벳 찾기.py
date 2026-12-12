S = input()
position = []
for chr in "abcdefghijklmnopqrstuvwxyz":
    position.append(S.find(chr))

print(*position)