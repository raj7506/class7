print("WELCOME TO MARKS RE-ARRANGER")
eng = int(input("Enter english marks:"))
math = int(input("Enter math marks:"))
sci = int(input("Enter science marks:"))
social = int(input("Enter social marks:"))
ai = int(input("Enter ai marks:"))
sum = eng + math + sci + social + ai
avg = sum/5
if avg>=91 and avg<=100:
    print("Your grade is A1")
elif avg>=81 and avg<=91:
    print("Your grade is A2")
elif avg>=71 and avg<=81:
    print("Your grade is B1")
elif avg>=61 and avg<=71:
    print("Your grade is B2")
elif avg>=51 and avg<=61:
    print("Your grade is C1")
elif avg>=41 and avg<=51:
    print("Your grade is C2")
elif avg>=33 and avg<=41:
    print("Your grade is E1")
elif avg>=0 and avg<=21:
    print("Your grade is E2")
else:
    print("Invalid input")