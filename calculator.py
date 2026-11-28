num1 = float(input("entr first number:"))
num2 = float(input("enter second number:"))
print("1.Addition")
print("2.Substraction")
print("3.Multiplication")
print("4.division")
choice=input("choose operation (1-4):")
if choice =="1":
    print("REsult:",num1+num2)
elif choice =="2":
    print("Result:",num1- num2)
elif choice =="3":
    print("Result:",num1*num2)
elif choice =="4":
    print("Result:",num1/num2)
else:
    print("Invalid choice")
