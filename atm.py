print("Welcome to ATM")

# Account Data
account = {
    "pin": 6969,
    "balance": 111119999999911333,
    "transactions": []
}

# PIN Authentication
attempts = 0
max_attempts = 3

while attempts < max_attempts:
    try:
        pin = int(input("Enter your PIN: "))
        if pin == account["pin"]:
            print("Access granted\n")
            break
        else:
            print("Incorrect PIN")
            attempts += 1
    except:
        print("Invalid input")

else:
    print("Too many attempts. You are blocked.")
    exit()

# Functions
def check_balance():
    print(f"Your balance is: ₹{account['balance']}")

def deposit():
    try:
        amount = int(input("Enter amount to deposit: "))
        if amount <= 0:
            print("Invalid amount")
            return
        account["balance"] += amount
        account["transactions"].append(f"Deposited ₹{amount}")
        print("Deposit successful")
    except:
        print("Invalid input")

def withdraw():
    try:
        amount = int(input("Enter amount to withdraw: "))
        if amount <= 0:
            print("Invalid amount")
            return
        if amount > account["balance"]:
            print("Insufficient balance")
        else:
            account["balance"] -= amount
            account["transactions"].append(f"Withdrew ₹{amount}")
            print("Withdrawal successful")
    except:
        print("Invalid input")

def show_transactions():
    if not account["transactions"]:
        print("No transactions yet")
    else:
        print("Transaction History:")
        for t in account["transactions"]:
            print("-", t)

# Main Menu Loop
while True:
    print("\n--- ATM MENU ---")
    print("1. Check Balance")
    print("2. Withdraw Money")
    print("3. Deposit Money")
    print("4. Transaction History")
    print("5. Exit")

    try:
        choice = int(input("Choose an option: "))
        
        if choice == 1:
            check_balance()
        elif choice == 2:
            withdraw()
        elif choice == 3:
            deposit()
        elif choice == 4:
            show_transactions()
        elif choice == 5:
            print("Thank you for using ATM")
            break
        else:
            print("Invalid choice")

    except:
        print("Enter a valid number")