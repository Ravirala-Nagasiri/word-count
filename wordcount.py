text = "the cat and the dog and the bird"
words = text.split()
counts = {}
for word in words:
    if word in counts:
        counts[word] = counts[word] + 1
    else:
        counts[word] = 1

for word, count in counts.items():
    print(f"{word}: {count}")