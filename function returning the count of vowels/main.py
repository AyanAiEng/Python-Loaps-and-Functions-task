def vowels_counting(word):
    count = 0
    for i in word:
        if i in "aeiou":
            count += 1
    return count
userin = str(input("Enter a word"))
st1 = vowels_counting(userin)
print(st1)       