list=[23,33,59,45,22]
even= []
odd=[]
for i in list:
  if i%2==0:
    even.append(i)
  else:
    odd.append(i)
print("even list is:", even)
print("odd list is:", odd)