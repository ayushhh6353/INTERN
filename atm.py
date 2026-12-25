name = input("Enter your name: ")

balance = 2500

print("1. Check Balance")
print("2. Deposit")
print("3. Withdraw")

choice = int(input("Enter your choice: "))

if choice == 1:
    print("Your balance is:", balance)

elif choice == 2:
    amount = int(input("Enter deposit amount: "))
    balance = balance + amount
    print("Amount deposited successfully!")

elif choice == 3:
    amount = int(input("Enter withdrawal amount: "))

    if amount <= balance and amount > 0:
        balance = balance - amount
        print("Withdrawal successful!")
    else:
        print("Insufficient balance or invalid amount")

else:
    print("Invalid choice")

print("Final Balance: ₹", balance)