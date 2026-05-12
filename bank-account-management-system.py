#Program to simulate bank account operationsincluding deposit,withdrawal,transfer and account management.
accounts = []
while True:
    acc_no = int(input("Enter account number: "))
    name = input("Enter name: ")
    balance = float(input("Enter balance: "))

    accounts.append([name, acc_no, balance])

    if input("Add more accounts? (yes/no): ") != "yes":
        break

while True:
    print("\n1) Withdraw")
    print("2) Deposit")
    print("3) Transfer")
    print("4) View accounts")
    print("5) Exit")

    ch = input("Choose: ")

    
    if ch == "1":
        acc_no = int(input("Account number: "))
        amt = float(input("Amount: "))

        for acc in accounts:
            if acc[1] == acc_no:
                if amt <= acc[2]:
                    acc[2] -= amt
                    print("Withdraw successful. Balance:", acc[2])
                else:
                    print("Insufficient balance")
                break
        else:
            print("Account not found")

    
    elif ch == "2":
        acc_no = int(input("Account number: "))
        amt = float(input("Amount: "))

        for acc in accounts:
            if acc[1] == acc_no:
                acc[2] += amt
                print("Deposit successful. Balance:", acc[2])
                break
        else:
            print("Account not found")

    
    elif ch == "3":
        from_acc = int(input("From account: "))
        to_acc = int(input("To account: "))
        amt = float(input("Amount: "))

        sender = receiver = None

        for acc in accounts:
            if acc[1] == from_acc:
                sender = acc
            if acc[1] == to_acc:
                receiver = acc

        if sender and receiver:
            if amt <= sender[2]:
                sender[2] -= amt
                receiver[2] += amt
                print("Transfer successful")
            else:
                print("Insufficient balance")
        else:
            print("Invalid account number")

    
    elif ch == "4":
        print(accounts)

    
    elif ch == "5":
        print("Thank you!")
        break
