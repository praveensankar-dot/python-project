#python slot machinne
import random
def spin_row():
    symbols = ["😊", "😍", "🤣", "🙌", "💕"]
    return [random.choice(symbols) for _ in range(3)]
def print_row(row):
    print(" | ".join(row))
def get_payout(row, bet):
    if row[0] == row[1] == row[2]:
        if row[0] == "😊":
            return bet * 10
        elif row[0] == "😍":
            return bet * 5
        elif row[0] == "🤣":
            return bet * 3
        elif row[0] == "🙌":
            return bet * 2
        elif row[0] == "💕":
            return bet * 1
    return 0
def main():
    balance = 100
    print("*********************************")
    print("Welcome to the Slot Machine!")
    print("symbols:😊 😍 🤣 🙌 💕")
    print("*********************************")
    while balance > 0:
        print(f"Your current balance is: ${balance}")
        bet=int(input("Enter your bet amount (or 0 to quit): "))
        if  bet < 0:
            print("Invalid bet amount. Please enter a positive number.")
            continue
        if bet>balance:
            print("You cannot bet more than your current balance.")
            continue
        if bet<=0:
            print("Thank you for playing! Goodbye!")
            continue
        balance -= bet

        row = spin_row()
        print("Spinning...")
        print_row(row)
        payout = get_payout(row, bet)
        if payout > 0:
            print(f"Congratulations! You won ${payout}!")
            balance += payout
        else:
            print("Sorry, you lost. Try again!")

if __name__ == "__main__":
    main()