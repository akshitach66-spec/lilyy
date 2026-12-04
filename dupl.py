numbers= [23,22,23,56,77,77,78,99]
unique_nums=[]
for i in numbers:
    if i not in unique_nums:
     unique_nums.append(i)
print(unique_nums)