"""
Simple Banking System
====================

A basic banking system with account management,
transactions, and data persistence.

Features:
- Create and manage accounts
- Deposit and withdraw money
- Transaction history
- JSON persistence
"""

import json
import os
import datetime

class BankAccount:
    """Individual bank account."""
    
    def __init__(self, account_number, owner_name, initial_balance=0):
        self.account_number = account_number
        self.owner_name = owner_name
        self.balance = initial_balance
        self.transactions = []
        self.created_at = datetime.datetime.now()
    
    def deposit(self, amount):
        """Deposit money into account."""
        if amount <= 0:
            print("Deposit amount must be positive!")
            return False
        
        self.balance += amount
        transaction = {
            'type': 'deposit',
            'amount': amount,
            'balance': self.balance,
            'timestamp': datetime.datetime.now().isoformat()
        }
        self.transactions.append(transaction)
        print(f"Deposited ${amount:.2f}. New balance: ${self.balance:.2f}")
        return True
    
    def withdraw(self, amount):
        """Withdraw money from account."""
        if amount <= 0:
            print("Withdrawal amount must be positive!")
            return False
        
        if amount > self.balance:
            print("Insufficient funds!")
            return False
        
        self.balance -= amount
        transaction = {
            'type': 'withdrawal',
            'amount': amount,
            'balance': self.balance,
            'timestamp': datetime.datetime.now().isoformat()
        }
        self.transactions.append(transaction)
        print(f"Withdrew ${amount:.2f}. New balance: ${self.balance:.2f}")
        return True
    
    def get_balance(self):
        """Get current balance."""
        return self.balance
    
    def get_transaction_history(self, limit=10):
        """Get recent transactions."""
        return self.transactions[-limit:]
    
    def to_dict(self):
        """Convert account to dictionary."""
        return {
            'account_number': self.account_number,
            'owner_name': self.owner_name,
            'balance': self.balance,
            'created_at': self.created_at.isoformat(),
            'transactions': self.transactions
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create account from dictionary."""
        account = cls(data['account_number'], data['owner_name'], data['balance'])
        account.created_at = datetime.datetime.fromisoformat(data['created_at'])
        account.transactions = data['transactions']
        return account
    
    def __str__(self):
        return f"Account {self.account_number}: {self.owner_name} - Balance: ${self.balance:.2f}"

class Bank:
    """Banking system manager."""
    
    def __init__(self, name="Python Bank"):
        self.name = name
        self.accounts = {}
        self.next_account_number = 1001
        self.load_accounts()
    
    def create_account(self, owner_name, initial_balance=0):
        """Create a new bank account."""
        account_number = f"ACC{self.next_account_number:04d}"
        self.next_account_number += 1
        
        account = BankAccount(account_number, owner_name, initial_balance)
        self.accounts[account_number] = account
        self.save_accounts()
        
        print(f"Account created: {account_number}")
        return account
    
    def get_account(self, account_number):
        """Get account by number."""
        return self.accounts.get(account_number)
    
    def transfer(self, from_account, to_account, amount):
        """Transfer money between accounts."""
        if amount <= 0:
            print("Transfer amount must be positive!")
            return False
        
        from_acc = self.get_account(from_account)
        to_acc = self.get_account(to_account)
        
        if not from_acc or not to_acc:
            print("One or both accounts not found!")
            return False
        
        if from_acc.withdraw(amount):
            to_acc.deposit(amount)
            print(f"Transferred ${amount:.2f} from {from_account} to {to_account}")
            self.save_accounts()
            return True
        
        return False
    
    def list_accounts(self):
        """List all accounts."""
        if not self.accounts:
            print("No accounts found!")
            return []
        
        return list(self.accounts.values())
    
    def get_total_deposits(self):
        """Get total deposits across all accounts."""
        return sum(account.balance for account in self.accounts.values())
    
    def save_accounts(self):
        """Save accounts to file."""
        data = {acc_num: account.to_dict() for acc_num, account in self.accounts.items()}
        with open("bank_accounts.json", "w") as file:
            json.dump(data, file, indent=2)
    
    def load_accounts(self):
        """Load accounts from file."""
        if os.path.exists("bank_accounts.json"):
            try:
                with open("bank_accounts.json", "r") as file:
                    data = json.load(file)
                    self.accounts = {acc_num: BankAccount.from_dict(acc_data) 
                                  for acc_num, acc_data in data.items()}
                
                # Update next account number
                if self.accounts:
                    max_num = max(int(acc.replace("ACC", "")) for acc in self.accounts.keys())
                    self.next_account_number = max_num + 1
                
            except (json.JSONDecodeError, KeyError):
                print("Error loading accounts file!")
                self.accounts = {}
        else:
            self.accounts = {}

def main():
    """Main function to run the banking system."""
    bank = Bank()
    
    # Create sample accounts
    alice = bank.create_account("Alice Johnson", 1000)
    bob = bank.create_account("Bob Smith", 500)
    charlie = bank.create_account("Charlie Brown", 2000)
    
    # Perform some transactions
    alice.deposit(500)
    bob.withdraw(100)
    charlie.deposit(300)
    
    # Transfer money
    bank.transfer(alice.account_number, bob.account_number, 200)
    
    # List all accounts
    print(f"\nAll accounts at {bank.name}:")
    for account in bank.list_accounts():
        print(f"  {account}")
    
    # Show transaction history
    print(f"\nTransaction history for {alice.owner_name}:")
    for transaction in alice.get_transaction_history():
        print(f"  {transaction['type'].title()}: ${transaction['amount']:.2f} - Balance: ${transaction['balance']:.2f}")
    
    # Show bank statistics
    print(f"\nBank Statistics:")
    print(f"  Total accounts: {len(bank.accounts)}")
    print(f"  Total deposits: ${bank.get_total_deposits():.2f}")
    
    # More transactions
    bob.deposit(200)
    alice.withdraw(100)
    
    print(f"\nFinal account balances:")
    for account in bank.list_accounts():
        print(f"  {account}")

if __name__ == "__main__":
    main()
