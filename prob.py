h1= int(input("enter first hour timestamp: "))
m1= int(input("enter first min timestamp: "))
s1= int(input("enter first sec timestamp: "))
h2= int(input("enter second hour timestamp:"))
m2= int(input("enter second min timestamp: "))
s2= int(input("enter second sec timestamp: "))
t1= h1*3600 + m1*60 + s1
t2= h2*3600 + m2*60 + s2
dif= abs(t2-t1)
print("time dif in seconds:", dif)