from datetime import datetime

class Account:
    def __init__(self, acc_num, pin, balance=0):
        self.acc_num = acc_num
        self.pin = pin
        self.balance = balance
        self.failed_attempts = 0
        self.frozen = False

    def deposit(self, amount):
        if self.frozen:
            return "Account frozen"
        if amount > 100000:
            return "Contact manager"
        self.balance += amount
        return f"Deposit successful. Balance: {self.balance}"

    def withdraw(self, amount, pin):
        if self.frozen:
            return "Account frozen"
        if pin != self.pin:
            self.failed_attempts += 1
            if self.failed_attempts >= 3:
                self.frozen = True
                return "Account frozen"
            return "Invalid PIN"
        if amount > 100000:
            return "Contact manager"
        if amount > self.balance:
            return "Insufficient balance"
        self.failed_attempts = 0
        self.balance -= amount
        return f"Withdraw successful. Balance: {self.balance}"

    def get_bal(self, pin):
        if pin != self.pin:
            return "Invalid PIN"
        return f"Current Balance: {self.balance}"


class Transaction:
    def __init__(self, from_acc, to_acc, amt, t_type):
        self.from_acc = from_acc
        self.to_acc = to_acc
        self.amt = amt
        self.type = t_type
        self.status = "pending"
        self.time_stamp = datetime.now()

    def execute(self):
        if self.amt > 100000:
            self.status = "contact manager"
            return self.status

        if self.type == "transfer":
            if self.from_acc.balance >= self.amt:
                self.from_acc.balance -= self.amt
                self.to_acc.balance += self.amt
                self.status = "success"
            else:
                self.status = "failed - insufficient balance"
        return self.status

    def rollback(self):
        if self.status == "success":
            self.to_acc.balance -= self.amt
            self.from_acc.balance += self.amt
            self.status = "rolled back"

    def getReceipt(self):
        return {
            "from": self.from_acc.acc_num,
            "to": self.to_acc.acc_num if self.to_acc else None,
            "amount": self.amt,
            "type": self.type,
            "status": self.status,
            "time": self.time_stamp
        }


class Customer:
    def __init__(self, customer_id, name, phone):
        self.customer_id = customer_id
        self.name = name
        self.phone = phone
        self.accounts = []
        self.beneficiaries = []

    def authenticate(self, customer_id):
        return self.customer_id == customer_id

    def add_account(self, account):
        self.accounts.append(account)

    def view_statement(self):
        return [acc.balance for acc in self.accounts]

    def addBeneficiary(self, account):
        self.beneficiaries.append(account)
 

class Bank:
    def __init__(self, bankCode, name):
        self.bankCode = bankCode
        self.name = name
        self.accounts = []

    def openAccount(self, account):
        self.accounts.append(account)

    def closeAccount(self, acc_num):
        self.accounts = [a for a in self.accounts if a.acc_num != acc_num]

    def calculateInterest(self, rate):
        for acc in self.accounts:
            acc.balance += acc.balance * rate / 100


class MiniStatement:
    def __init__(self):
        self.transactions = []

    def generate(self, accountNumber):
        return [t.getReceipt() for t in self.transactions if t.from_acc.acc_num == accountNumber]

    def filterbyDate(self, accountNumber, date):
        return [
            t.getReceipt()
            for t in self.transactions
            if t.from_acc.acc_num == accountNumber and t.time_stamp.date() == date
        ]

    def exporttopdf(self, accountNumber):
        return self.generate(accountNumber)


def main():
    acc1 = Account(1001, 1234, 5000)
    acc2 = Account(1002, 5678, 3000)

    bank = Bank("001", "ABC Bank")
    bank.openAccount(acc1)
    bank.openAccount(acc2)

    stmt = MiniStatement()

    pin = int(input("Enter PIN: "))

    while True:
        print("\n1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Transfer")
        print("5. Mini Statement")
        print("6. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            print(acc1.get_bal(pin))

        elif choice == "2":
            amt = int(input("Enter amount: "))
            result = acc1.deposit(amt)
            print(result)

        elif choice == "3":
            amt = int(input("Enter amount: "))
            result = acc1.withdraw(amt, pin)
            print(result)

        elif choice == "4":
            amt = int(input("Enter amount: "))
            txn = Transaction(acc1, acc2, amt, "transfer")
            status = txn.execute()
            stmt.transactions.append(txn)
            print("Transaction:", status)

        elif choice == "5":
            print(stmt.generate(1001))

        elif choice == "6":
            print("Thank you")
            break
        
            
        else:
            print("Invalid option")


if __name__ == "__main__":
    main()