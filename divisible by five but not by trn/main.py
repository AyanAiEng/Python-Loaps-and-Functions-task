# Print the sum of all numbers from 1 to 100 that are divisible by 5 but not divisible by 10.
for i in range(101):
    if i % 5 == 0 and not i % 10 == 0:
        print(i)