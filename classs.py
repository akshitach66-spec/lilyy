//delete characters at indices divisble by 3
a = input("Enter a string: ")
result=""

for i in range(len(a)):
    if i % 3 != 0:
        result += a[i]
print("new string:", result)
