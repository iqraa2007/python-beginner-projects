while True:
    print("\n---CALCULATOR ---")
    print("1.Addition")
    print("2.Substraction")
    print("3.Multiplication")
    print("4.division")
    print("5.exit")
    choice=input("Enter you choice:")
    if choice =="5":
        print("Thank you for using the calculator!")
        break
    elif choice =="1" or choice =="2:" or choice =="3" or choice =="4":
        num1 = float(input("enter first number:"))
        num2 = float(input("enter second number:"))
        if choice =="1":
            print("Result:",num1+ num2)
        elif choice =="2":
            print("Result:",num1-num2)
        elif choice =="3":
            print("Result:",num1*num2)
        elif choice =="4":
            print("Result:",num1/num2)
        else:
            print("invalid choice!")
