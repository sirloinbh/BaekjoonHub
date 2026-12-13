word = input()

a, b = divmod(len(word), 10)

for i in range(a):
    print(word[10 * i:10 * i + 10])

print(word[10 * a:10 * a + b])