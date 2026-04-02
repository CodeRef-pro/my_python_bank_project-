correct_username = "shev"
password = "shevaan"
attemps = 0
while attemps < 3:
    input_username = input("Enter your username: ")
    input_password = input("Please enter your password: ")
    if input_username == correct_username and input_password == password:
        print("logged in")
        break
    else:
        print("Invalid username or password")
        attemps += 1
else:
    print("access denied")
    exit()
balance = 1000
history = []
while True:
    print("\n1 - check balance")
    print("2 - deposit")
    print("3 - withdraw")
    print("4 - show history")
    print("5 - exit")
    print("6 - change password")
    print("7 _ change username")
    choice = input("Enter your choice: ")
    if choice == "1":
        print(f"Current Balance: Rs.{balance}")
    elif choice == "2":
        deposit_amount = int(input("Enter diposit amount: "))
        balance += deposit_amount
        history.append(f"deposit: {deposit_amount}")
        print("Deposit successful!")
    elif choice == "3":
        withdraw_amount = int(input("Enter withdraw amount: "))
        balance = float(balance)
        withdraw_amount = float(withdraw_amount)
        if withdraw_amount > balance - 100:
           print("Transaction failed: Minimum balance of 100 required")
        else:
          balance -= withdraw_amount
          print(f"Withdraw successful! New balance: {balance}")
          history.append(f"withdraw: {withdraw_amount}")
    elif choice == "4":
        print("\n---History---")
        if not history:
            print("No transactions")
        else:
            for item in history:
             print(item)
    elif choice == "5":
        print("\n___Exiting___")
        break

    elif choice == "6":
        current_password = input("Enter your current password: ")
        if current_password == password:
            new_password = input("Enter new password: ")
            password = new_password
            print("Password changed successfully!")
        else:
            print("Invalid password")
    elif choice == "7":
        current_username = input("Enter your current username: ")
        current_password = input("Please enter your password: ")
        if current_username == correct_username and current_password == password:
            new_username = input("Enter new username: ")
            correct_username = new_username
            print("Username changed successfully!")
        else:
            print("Invalid username or password")
    else:
        print("invalid choice")


