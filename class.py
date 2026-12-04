//to calculate the root of a quadratic equation
import math
a= float(input("Enter coefficient a:"))
b=float(input("Enter coefficient b:"))
c= float(input("Enter coefficient c:"))
d= b**2 - 4*a*c
if d>0:
    root1= (-b +math.sqrt(d))/(2*a)
    root2= (-b -math.sqrt(d))/(2*a)
    print("Two real numbers:", root1, "and", root2)
elif(d==0):
    root= -b/(2*a)
    print("one real root:", root)
else:
    realPart= -b /(2*a)
    imagPart= math.sqrt(-d)/(2*a)
    print("Complex roots:", realPart, "+", imagPart, "i and", realPart, "-" , imagPart,"i")
    