class BankAccount:
    def __init__(self, account_holder, balance=0):
        self.account_holder=account_holder
        self.balance=balance

    def deposite(self, amount):
        if amount>0:
            self.balance+=amount
            print(f"Deposited ${amount}. Current balance: ${self.balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self,amount):
        if amount>0:
            if self.balance>=amount:
                self.balance-=amount
                print(f"Withdraw ${amount}. Current balance: ${self.balance}")
            else:
                print(f"Insufficient Funds. Current balance: ${self.balance}")
        else:
            print("Withdraw amount must be positive.")

    def check_balance(self):
        print(f"Current balance: ${self.balance}")
        print(f"Account_holder is: {self.account_holder}")
            

def main():

    account = BankAccount("Dhar", 3000)

    while True:
        print("\n--------- Welcome TO Banking System Money Transfer -------")
        print("")
        print("1. Deposite")
        print("2. withdraw")
        print("3. Check balance")
        print("4. Exit")
        print("")
    
        choice = input("choose an option: ")

        if choice == '1':
            print("")
            print("depositing money")
            amount = float(input("Enter amount to deposite: $"))
            account.deposite(amount)

        elif choice == '2':
            print("Withdrawing money")
            amount = float(input("Enter amount to withdraw: $"))
            account.withdraw(amount)

        elif choice == '3':
            print("Checking money status")
            account.check_balance()

        elif choice == '4':
            print("")
            print("Existing the banking system, Googbye..! have a wonderful day")
            print("")
            break

        else:
            print("Please choose a number between 1 and 4")



if __name__ == '__main__':
    main()
