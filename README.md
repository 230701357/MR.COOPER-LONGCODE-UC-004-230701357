README

Banking System Simulation Using Object-Oriented Programming in Python

Problem Statement
The objective of this project is to design and implement a simplified banking system that simulates real-world banking operations. The system should allow customers to perform core financial activities such as depositing money, withdrawing funds, transferring money between accounts, and viewing transaction statements. Additionally, the system must include basic security mechanisms like PIN authentication, account freezing after multiple failed attempts, and transaction limits.

This project aims to demonstrate the application of object-oriented programming principles to model real-world entities such as accounts, customers, banks, and transactions in a structured and maintainable way.

Approach and Logic Used
The system is built using object-oriented design, where each real-world entity is represented as a class. The key components and their responsibilities are as follows:

Account
Handles all account-level operations including deposit, withdrawal, and balance inquiry. It enforces security rules such as PIN validation, limiting transaction amounts, and freezing the account after three incorrect PIN attempts.

Transaction
Manages fund transfers between accounts. It ensures that sufficient balance exists before executing a transaction and supports rollback functionality in case of failures. Each transaction records details such as source account, destination account, amount, status, and timestamp.

Customer
Represents a bank customer. A customer can have multiple accounts and can manage beneficiaries. It also includes basic authentication functionality.

Bank
Maintains a collection of accounts and provides operations such as opening and closing accounts. It also includes functionality to calculate and apply interest across all accounts.

MiniStatement
Stores and retrieves transaction history. It allows users to generate statements for a specific account and filter transactions by date. It also provides a placeholder method for exporting statements.

Main Execution Logic
The program runs as a command-line interface. It continuously prompts the user to choose operations such as checking balance, depositing money, withdrawing funds, transferring money, and viewing a mini statement. Based on user input, corresponding methods are invoked.

Security and Constraints Implemented
PIN-based authentication for sensitive operations
Account freeze after three failed PIN attempts
Transaction limit for deposits, withdrawals, and transfers
Validation for insufficient balance
Transaction logging with timestamps

Steps to Execute the Code

Step 1
Ensure Python is installed on your system (Python 3.x recommended).

Step 2
Download or clone the repository to your local machine.

Step 3
Navigate to the project directory using the terminal.

Step 4
Run the Python script using the command
python filename.py

Step 5
Enter the PIN when prompted and interact with the menu-driven interface.

Step 6
Select options from the menu to perform operations such as deposit, withdrawal, transfer, or viewing statements.

Step 7
Exit the application by selecting the exit option.

Expected Output
The system will display a menu of banking operations. Based on user input, it will perform the requested action and print the result, such as updated balance, transaction status, or mini statement.

Code Reference
The implementation includes classes for Account, Transaction, Customer, Bank, and MiniStatement along with a main execution function that drives the program flow. 

Verification
The code has been structured to handle common edge cases such as invalid PIN, insufficient balance, and transaction limits. Ensure all inputs are provided correctly during execution. The program runs without errors when executed in a standard Python environment.

Conclusion
This project demonstrates how object-oriented programming can be effectively used to model a banking system. It highlights concepts such as encapsulation, modular design, and real-world simulation while maintaining simplicity and clarity in implementation.
