
user_in = str(input("Enter a word"))

count = 0
for i in user_in:
    if i.lower() in 'aeiou':
        count += 1
print(count)