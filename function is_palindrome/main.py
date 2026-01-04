# def is_palindrome(word):
#     wordreversed = word[::-1]
#     if word.lower() == wordreversed.lower():
#         return True
#     else:
#         return False
    
# st2 = is_palindrome('hello')
# print(st2)

def are_palindromes(input_data):

    if isinstance(input_data,str):
        input_data = [input_data]

    for word in input_data:
        if word.lower() == word[::-1].lower():
            print(word ,'is palindrome')
        else:
            print(word ,'is not palindrome')



are_palindromes(input_data=["madam", "racecar", "noon", "level", "hello", "apple", "python", "world", "civic", "data"]
)

# def check_each_palindrome(input_data):
#     # 🧠 Step 1: If the input is just one word (a string), convert it into a list
#     if isinstance(input_data, str):
#         input_data = [input_data]

#     # 🔁 Step 2: Loop through each word in the list
#     for word in input_data:
#         # 🧠 Step 3: Compare the word to its reversed version (case-insensitive)
#         if word.lower() == word[::-1].lower():
#             # ✅ If it's a palindrome, print this
#             print(f"{word} is a palindrome ✅")
#         else:
#             # ❌ If it's not, print this
#             print(f"{word} is NOT a palindrome ❌")
