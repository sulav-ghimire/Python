
word = input("Enter a word: ")

if len(word) > 1:
    swapped = word[-1] + word[1:-1] + word[0]
else:
    swapped = word

print("New word:", swapped)