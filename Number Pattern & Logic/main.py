# Print the following pattern using loops:

# 1
# 1 2
# 1 2 3
# 1 2 3 4
# 1 2 3 4 5

# for i in range(0,6):
#     for j in range(1,i+ 1):
#         print(j , end = "")
#     print()

# Change the pattern to this:

# 5
# 5 4
# 5 4 3
# 5 4 3 2
# 5 4 3 2 1

for i in range(5,0,-1):
    for j in range(5,i-1,-1):
        print(j, end="")
    print()
for i in range(0,6):
    for j in range(1,i+1):
        print(j, end="")
    print()