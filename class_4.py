# a = 200
# b = 33
# if b > a:
#   print("b is greater than a")
# elif a > b:
#     print("a is greater than b")
# else:
#     print(" ")
    
    
# # The elif keyword

# a = 33
# b = 33
# if b > a:
#   print("b is greater than a")
# elif a == b:
#   print("a and b are equal")
#   a = 200
# b = 33
# if b > a:
#   print("b is greater than a")
# elif a == b:
#   print("a and b are equal")
# else:
#   print("a is greater than b")

# a = 200
# b = 33
# c = 500
# if a > b and c > a:
#   print("Both conditions are True")


# a = 200
# b = 33
# c = 500
# if a > b or a > c:
#   print("At least one of the conditions is True")


# a = 33
# b = 200
# if not a > b:
#   print("a is NOT greater than b")

a= int(input("Enter first number"))
b= int(input("Enter second number"))
c= int(input("Enter third number"))

if a>b and a>c:
    print(a, "is greater")
elif b>a and b>c:
    print(b, "is greater")
if c>a and c>b:
    print(c, "is greater")
    