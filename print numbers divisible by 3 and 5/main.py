# Print all numbers from 1 to 50 that are divisible by 3 or 5, and at the end, print how many such numbers there were.
result = []
for i in range(1,51):
   if i % 3 == 0 or i % 5 == 0:
    print(i)
    result.append(i)

print(result)
result = sum(result)
print(result)