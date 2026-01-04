
def is_prime(num):
    if num < 2:
        return False
    for i in range(2,num):
        if num % i == 0:
            return False
    return True

user_in = int(input('Enter a number: '))
if is_prime(user_in):
    print(user_in ,'is a prime number')
else:
    print(user_in ,'is a not prime number')
# print(h)

# def h(if):
#     for i in range(2,num):
#         print(i)
# # h(num = 1,2,3,4,5,6)
# def is_prime(num):
#     if num < 2:
#         return False
#     for i in range(2, num):
#         if num % i == 0:
#             return False
#     return True  # ← Now it’s outside the loop, correct!
# user_in = int(input('Enter a number: '))
# is_prime(user_in)