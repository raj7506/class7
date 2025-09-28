x = 5
#print python program to ilustrate the use of is identity operator
print(type(x))
if (type (x)is int):
    print("True")
else:
    print("False")
x = 5.0
if (type(x) is float):
    print("True")
else:
    print("False")
x = 20
y = 20
if (x is y):
    print("x and y are the same identity")
y = 30
if (x is not y):
    print("x and y have different identity")