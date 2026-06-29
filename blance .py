blance =10000
while True:
    print("\n 1.check balance \n 2.Deposit \n 3.Withdraw \n 4.Exit")
    choice=int(input("Enter your choice: "))
    if choice==1:
        print("Your balance is: ",blance)
    elif choice==2:
        amount=int(input("Enter the amount to deposit: "))
        blance+=amount
        print("Amount deposited successfully. New balance is: ",blance)
    elif choice==3:
        amount=int(input("Enter the amount to withdraw: "))
        if amount>blance:
            print("Insufficient balance. Your balance is: ",blance)
        else:
            blance-=amount
            print("Amount withdrawn successfully. New balance is: ",blance)
    elif choice==4:
        print("visit again . Goodbye!")
        break
