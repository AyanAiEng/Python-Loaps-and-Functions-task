def count_vols_consonants(word):
    vowels = 0
    consonants = 0
    for i in word:
        if i.isalpha():
            if i.lower() in 'aeiou':
                vowels +=  1
            else:  
                consonants += 1     
    return vowels,consonants
user_in = str(input('Enter a word: to find consonants and vowels '))
v,c= count_vols_consonants(user_in)
print(f"Vowels:{v}\nConsonants:{c}")
# def count_vowels_consonants(word):
#     vowels = 0
#     consonants = 0
#     for i in word:
#         if i.isalpha():
#             if i.lower() in 'aeiou':
#                 vowels += 1
#             else:
#                 consonants += 1
#     return vowels, consonants

# user_in = input("Enter a word to find vowels and consonants: ")
# v, c = count_vowels_consonants(user_in)
# print(f"Vowels: {v}, Consonants: {c}")
