def is_perfect_square(num):
    if num < 0 :
        print('NOt possible to check the square root of negstive value')
        return False
    sqrroot = num ** 0.5
    is_int = sqrroot.is_integer()
    return is_int
for attempts in range(3):
    try:
        user_in = int(input("Enter a number: to check if it is a perfect square "))
        st1 = is_perfect_square(user_in)
        print(st1)
        break
    except ValueError:
        attempts_left = 2 - attempts
        if attempts_left > 0:
            print(f"Invalid input. Try again {attempts_left} attempts left")
        else:
            print("Invalid input. No attempts left. Program stopped.")
 
        # print('Invalid input')
# def is_perfect_square(num):
#     if num < 0:
#         print('Not possible to check the square root of a negative value')
#         return False
#     sqrroot = num ** 0.5
#     is_int = sqrroot.is_integer()
#     return is_int

# for attempt in range(3):
#     try:
#         user_in = int(input("Enter a number to check if it's a perfect square: "))
#         st1 = is_perfect_square(user_in)
#         print(st1)
#         break
#     except ValueError:
#         attempts_left = 2 - attempt
#         if attempts_left > 0:
#             print(f"Invalid input. Try again ({attempts_left} attempts left)")
#         else:
#             print("Invalid input. No attempts left. Program stopped.")
