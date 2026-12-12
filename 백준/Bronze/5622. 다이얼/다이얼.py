chr_list = ["", "", "", "ABC", "DEF", "GHI", "JKL", "MNO", "PQRS", "TUV", "WXYZ"]
word = input()
sum = 0
for chr in word:
    for chr2 in chr_list:
        if chr in chr2:
            sum += chr_list.index(chr2)

print(sum)