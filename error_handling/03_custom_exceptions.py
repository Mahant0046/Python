"""
Custom Exceptions
=================

Creating and using custom exception classes for specific error scenarios.
Custom exceptions make error handling more precise and meaningful.
"""

# Basic custom exception
class CustomError(Exception):
    """Base custom exception class."""
    pass

class InvalidInputError(CustomError):
    """Exception for invalid input."""
    def __init__(self, message, input_value=None):
        super().__init__(message)
        self.input_value = input_value

class ValidationError(CustomError):
    """Exception for validation failures."""
    def __init__(self, field, value, reason):
        message = f"Validation failed for {field}: {reason}"
        super().__init__(message)
        self.field = field
        self.value = value
        self.reason = reason

# Real-world example: User registration system
class UserRegistrationError(Exception):
    """Base exception for user registration errors."""
    pass

class DuplicateUserError(UserRegistrationError):
    """Exception when user already exists."""
    def __init__(self, username):
        super().__init__(f"User '{username}' already exists")
        self.username = username

class InvalidEmailError(UserRegistrationError):
    """Exception for invalid email format."""
    def __init__(self, email):
        super().__init__(f"Invalid email format: {email}")
        self.email = email

class WeakPasswordError(UserRegistrationError):
    """Exception for weak passwords."""
    def __init__(self, password):
        super().__init__(f"Password too weak: {password}")
        self.password = password

class UserRegistration:
    """User registration system with custom exceptions."""
    
    def __init__(self):
        self.users = {}
    
    def validate_email(self, email):
        """Validate email format."""
        import re
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(pattern, email):
            raise InvalidEmailError(email)
        return True
    
    def validate_password(self, password):
        """Validate password strength."""
        if len(password) < 8:
            raise WeakPasswordError(password)
        if not any(c.isupper() for c in password):
            raise WeakPasswordError(password)
        if not any(c.isdigit() for c in password):
            raise WeakPasswordError(password)
        return True
    
    def register_user(self, username, email, password):
        """Register new user."""
        try:
            # Check for duplicate user
            if username in self.users:
                raise DuplicateUserError(username)
            
            # Validate email
            self.validate_email(email)
            
            # Validate password
            self.validate_password(password)
            
            # Register user
            self.users[username] = {
                'email': email,
                'password': password,
                'created_at': '2024-01-01'
            }
            
            print(f"User '{username}' registered successfully!")
            return True
            
        except DuplicateUserError as e:
            print(f"Registration failed: {e}")
        except InvalidEmailError as e:
            print(f"Registration failed: {e}")
        except WeakPasswordError as e:
            print(f"Registration failed: {e}")
        
        return False

# Real-world example: Bank account system
class BankAccountError(Exception):
    """Base exception for bank account errors."""
    pass

class InsufficientFundsError(BankAccountError):
    """Exception for insufficient funds."""
    def __init__(self, balance, amount):
        super().__init__(f"Insufficient funds: balance=${balance}, attempted=${amount}")
        self.balance = balance
        self.amount = amount

class AccountNotFoundError(BankAccountError):
    """Exception when account doesn't exist."""
    def __init__(self, account_number):
        super().__init__(f"Account {account_number} not found")
        self.account_number = account_number

class InvalidTransactionError(BankAccountError):
    """Exception for invalid transactions."""
    def __init__(self, transaction_type, reason):
        super().__init__(f"Invalid {transaction_type}: {reason}")
        self.transaction_type = transaction_type
        self.reason = reason

class BankAccount:
    """Bank account with custom exceptions."""
    
    def __init__(self, account_number, initial_balance=0):
        self.account_number = account_number
        self.balance = initial_balance
        self.transactions = []
    
    def deposit(self, amount):
        """Deposit money into account."""
        try:
            if amount <= 0:
                raise InvalidTransactionError("deposit", "Amount must be positive")
            
            self.balance += amount
            self.transactions.append(f"Deposit: ${amount}")
            print(f"Deposited ${amount}. New balance: ${self.balance}")
            return True
            
        except InvalidTransactionError as e:
            print(f"Deposit failed: {e}")
            return False
    
    def withdraw(self, amount):
        """Withdraw money from account."""
        try:
            if amount <= 0:
                raise InvalidTransactionError("withdrawal", "Amount must be positive")
            
            if amount > self.balance:
                raise InsufficientFundsError(self.balance, amount)
            
            self.balance -= amount
            self.transactions.append(f"Withdrawal: ${amount}")
            print(f"Withdrew ${amount}. New balance: ${self.balance}")
            return True
            
        except InvalidTransactionError as e:
            print(f"Withdrawal failed: {e}")
            return False
        except InsufficientFundsError as e:
            print(f"Withdrawal failed: {e}")
            return False
    
    def get_balance(self):
        """Get current balance."""
        return self.balance
    
    def get_transactions(self):
        """Get transaction history."""
        return self.transactions

class Bank:
    """Bank system with multiple accounts."""
    
    def __init__(self):
        self.accounts = {}
    
    def create_account(self, account_number, initial_balance=0):
        """Create new bank account."""
        if account_number in self.accounts:
            print(f"Account {account_number} already exists!")
            return None
        
        account = BankAccount(account_number, initial_balance)
        self.accounts[account_number] = account
        print(f"Account {account_number} created with balance ${initial_balance}")
        return account
    
    def get_account(self, account_number):
        """Get account by number."""
        if account_number not in self.accounts:
            raise AccountNotFoundError(account_number)
        return self.accounts[account_number]
    
    def transfer(self, from_account, to_account, amount):
        """Transfer money between accounts."""
        try:
            # Get accounts
            sender = self.get_account(from_account)
            receiver = self.get_account(to_account)
            
            # Validate amount
            if amount <= 0:
                raise InvalidTransactionError("transfer", "Amount must be positive")
            
            # Perform transfer
            if sender.withdraw(amount):
                receiver.deposit(amount)
                print(f"Transferred ${amount} from {from_account} to {to_account}")
                return True
            
            return False
            
        except AccountNotFoundError as e:
            print(f"Transfer failed: {e}")
            return False
        except InvalidTransactionError as e:
            print(f"Transfer failed: {e}")
            return False

# Real-world example: File processing system
class FileProcessingError(Exception):
    """Base exception for file processing errors."""
    pass

class FileCorruptedError(FileProcessingError):
    """Exception for corrupted files."""
    def __init__(self, filename, reason):
        super().__init__(f"File {filename} is corrupted: {reason}")
        self.filename = filename
        self.reason = reason

class UnsupportedFormatError(FileProcessingError):
    """Exception for unsupported file formats."""
    def __init__(self, filename, format_type):
        super().__init__(f"Unsupported format: {format_type} in file {filename}")
        self.filename = filename
        self.format_type = format_type

class FileProcessor:
    """File processor with custom exceptions."""
    
    def __init__(self):
        self.supported_formats = ['txt', 'csv', 'json']
    
    def process_file(self, filename):
        """Process file with error handling."""
        try:
            # Check file extension
            extension = filename.split('.')[-1].lower()
            if extension not in self.supported_formats:
                raise UnsupportedFormatError(filename, extension)
            
            # Simulate file processing
            print(f"Processing {filename}...")
            
            # Simulate potential corruption
            import random
            if random.random() < 0.2:  # 20% chance of corruption
                raise FileCorruptedError(filename, "Invalid header")
            
            # Process content
            content = f"Processed content from {filename}"
            print(f"Successfully processed {filename}")
            return content
            
        except UnsupportedFormatError as e:
            print(f"Processing failed: {e}")
            return None
        except FileCorruptedError as e:
            print(f"Processing failed: {e}")
            return None
        except Exception as e:
            print(f"Unexpected error: {e}")
            return None

if __name__ == "__main__":
    print("=== Custom Exceptions Demo ===")
    
    # Test user registration
    print("\n--- User Registration ---")
    registration = UserRegistration()
    
    # Valid registration
    registration.register_user("alice", "alice@example.com", "SecurePass123")
    
    # Duplicate user
    registration.register_user("alice", "alice2@example.com", "SecurePass123")
    
    # Invalid email
    registration.register_user("bob", "invalid-email", "SecurePass123")
    
    # Weak password
    registration.register_user("charlie", "charlie@example.com", "weak")
    
    # Test bank account system
    print("\n--- Bank Account System ---")
    bank = Bank()
    
    # Create accounts
    bank.create_account("1001", 1000)
    bank.create_account("1002", 500)
    
    # Test transactions
    account1 = bank.get_account("1001")
    account2 = bank.get_account("1002")
    
    account1.deposit(200)
    account1.withdraw(100)
    account1.withdraw(2000)  # Should fail
    
    # Test transfer
    bank.transfer("1001", "1002", 300)
    bank.transfer("1001", "1002", 2000)  # Should fail
    
    # Test file processing
    print("\n--- File Processing ---")
    processor = FileProcessor()
    
    # Test supported format
    processor.process_file("document.txt")
    
    # Test unsupported format
    processor.process_file("image.png")
    
    # Test with different formats
    processor.process_file("data.csv")
    processor.process_file("config.json")
