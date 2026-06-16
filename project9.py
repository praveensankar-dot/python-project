#banking program
def show_balance(balance):
    print(f"Your current balance is: ${balance:.2f}")
def deposit(balance):
    amount = float(input("Enter the amount to deposit: "))
    if amount > 0:
        balance += amount
        print(f"You have deposited: ${amount:.2f}")
    else:
        print("Invalid amount. Please enter a positive number.")
    return balance    
def withdraw(balance):
    amount = float(input("Enter the amount to withdraw: "))
    if amount > 0:
        if amount <= balance:
            balance -= amount
            print(f"You have withdrawn: ${amount:.2f}")
        else:
            print("Insufficient funds.")
    else:
        print("Invalid amount. Please enter a positive number.")
    return balance
def main():
    balance =   0.0
    running = True
    while running:
        print("\nWelcome to the Banking Program")
        print("1. Show Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")
        choice = input("Please select an option (1-4): ")
        
        if choice == '1':
            show_balance(balance)
        elif choice == '2':
            balance = deposit(balance)
        elif choice == '3':
            balance = withdraw(balance)
        elif choice == '4':
            print("Thank you for using the Banking Program. Goodbye!")
            running = False
        else:
            print("Invalid option. Please select a number between 1 and 4.")
if __name__ == "__main__":
    main()        