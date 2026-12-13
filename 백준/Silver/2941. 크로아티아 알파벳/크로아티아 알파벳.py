word = input()
cro_alpha_2 = ["c=", "c-", "d-", "lj", "nj", "s=", "z="]
cro_alpha_3 = ["dz="]

for c1 in cro_alpha_3:
    word = word.replace(c1, "3")

for c2 in cro_alpha_2:
    word = word.replace(c2, "2")

print(len(word))