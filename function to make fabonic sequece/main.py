def fabonic(num):
    if num < 0:
        return None
    elif num == 0:
        return 0
    elif num == 1:
        return 1
    else:
        return fabonic(num - 1) + fabonic(num -2)
# try:
user_in = int(input('Enter a number of which yu want ot find Fibonacci: '))
# except:
#     print('Invaild input')
st1 = fabonic(user_in)
print(st1)