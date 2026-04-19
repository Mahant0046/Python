"""
Password Manager Project
========================

A secure password management system demonstrating encryption,
data persistence, and security best practices.
"""

import json
import os
import secrets
import hashlib
from datetime import datetime
from pathlib import Path
from cryptography.fernet import Fernet

class PasswordManager:
    """Secure password manager with encryption."""
    
    def __init__(self, filename="passwords.enc"):
        self.filename = filename
        self.master_key = None
        self.passwords = {}
        self.cipher = None
    
    def generate_key(self):
        """Generate a new encryption key."""
        return Fernet.generate_key()
    
    def set_master_password(self, master_password):
        """Set master password and derive encryption key."""
        # Derive key from master password using PBKDF2
        salt = secrets.token_bytes(16)
        key = hashlib.pbkdf2_hmac(
            'sha256',
            master_password.encode(),
            salt,
            100000,
            dklen=32
        )
        
        # Convert to Fernet key
        self.master_key = base64_url_encode(key)
        self.cipher = Fernet(self.master_key)
        
        # Store salt for future key derivation
        self.salt = salt
    
    def load_passwords(self):
        """Load and decrypt passwords from file."""
        if not os.path.exists(self.filename):
            print("No password file found. Starting fresh.")
            return
        
        try:
            with open(self.filename, 'rb') as file:
                encrypted_data = file.read()
            
            if self.cipher:
                decrypted_data = self.cipher.decrypt(encrypted_data)
                self.passwords = json.loads(decrypted_data.decode())
                print(f"Loaded {len(self.passwords)} passwords")
            else:
                print("Master password not set. Cannot decrypt passwords.")
                
        except Exception as e:
            print(f"Error loading passwords: {e}")
            self.passwords = {}
    
    def save_passwords(self):
        """Encrypt and save passwords to file."""
        if not self.cipher:
            print("Master password not set. Cannot save passwords.")
            return
        
        try:
            data = json.dumps(self.passwords).encode()
            encrypted_data = self.cipher.encrypt(data)
            
            with open(self.filename, 'wb') as file:
                file.write(encrypted_data)
            
            print(f"Saved {len(self.passwords)} passwords")
            
        except Exception as e:
            print(f"Error saving passwords: {e}")
    
    def add_password(self, service, username, password, notes=""):
        """Add a new password entry."""
        if service in self.passwords:
            print(f"Password for '{service}' already exists")
            return False
        
        entry = {
            'username': username,
            'password': password,
            'notes': notes,
            'created_at': datetime.now().isoformat(),
            'updated_at': datetime.now().isoformat()
        }
        
        self.passwords[service] = entry
        self.save_passwords()
        print(f"Added password for: {service}")
        return True
    
    def get_password(self, service):
        """Get password for a service."""
        if service not in self.passwords:
            print(f"Password for '{service}' not found")
            return None
        
        entry = self.passwords[service]
        return entry
    
    def update_password(self, service, username=None, password=None, notes=None):
        """Update an existing password entry."""
        if service not in self.passwords:
            print(f"Password for '{service}' not found")
            return False
        
        entry = self.passwords[service]
        
        if username is not None:
            entry['username'] = username
        if password is not None:
            entry['password'] = password
        if notes is not None:
            entry['notes'] = notes
        
        entry['updated_at'] = datetime.now().isoformat()
        self.save_passwords()
        print(f"Updated password for: {service}")
        return True
    
    def delete_password(self, service):
        """Delete a password entry."""
        if service not in self.passwords:
            print(f"Password for '{service}' not found")
            return False
        
        del self.passwords[service]
        self.save_passwords()
        print(f"Deleted password for: {service}")
        return True
    
    def list_services(self):
        """List all services with stored passwords."""
        if not self.passwords:
            print("No passwords stored")
            return []
        
        services = list(self.passwords.keys())
        services.sort()
        return services
    
    def search_passwords(self, query):
        """Search for passwords by service name or username."""
        query = query.lower()
        results = []
        
        for service, entry in self.passwords.items():
            if (query in service.lower() or 
                query in entry['username'].lower()):
                results.append((service, entry))
        
        return results
    
    def generate_strong_password(self, length=16, include_symbols=True):
        """Generate a strong random password."""
        alphabet = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
        if include_symbols:
            alphabet += "!@#$%^&*()_+-=[]{}|;:,.<>?"
        
        password = ''.join(secrets.choice(alphabet) for _ in range(length))
        return password
    
    def check_password_strength(self, password):
        """Check password strength."""
        score = 0
        feedback = []
        
        # Length check
        if len(password) >= 12:
            score += 2
        elif len(password) >= 8:
            score += 1
        else:
            feedback.append("Password is too short")
        
        # Character variety
        if any(c.islower() for c in password):
            score += 1
        else:
            feedback.append("Add lowercase letters")
        
        if any(c.isupper() for c in password):
            score += 1
        else:
            feedback.append("Add uppercase letters")
        
        if any(c.isdigit() for c in password):
            score += 1
        else:
            feedback.append("Add numbers")
        
        if any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in password):
            score += 1
        else:
            feedback.append("Add special characters")
        
        # Determine strength
        if score >= 5:
            strength = "Strong"
        elif score >= 3:
            strength = "Medium"
        else:
            strength = "Weak"
        
        return {
            'strength': strength,
            'score': score,
            'feedback': feedback
        }
    
    def export_passwords(self, filename, format="json"):
        """Export passwords to file (unencrypted - use with caution)."""
        try:
            if format == "json":
                with open(filename, 'w') as file:
                    json.dump(self.passwords, file, indent=2)
            elif format == "csv":
                import csv
                with open(filename, 'w', newline='') as file:
                    writer = csv.writer(file)
                    writer.writerow(['Service', 'Username', 'Password', 'Notes', 'Created', 'Updated'])
                    for service, entry in self.passwords.items():
                        writer.writerow([
                            service, 
                            entry['username'], 
                            entry['password'], 
                            entry['notes'],
                            entry['created_at'],
                            entry['updated_at']
                        ])
            
            print(f"Exported {len(self.passwords)} passwords to {filename}")
            print("WARNING: Exported file is unencrypted!")
            
        except Exception as e:
            print(f"Error exporting passwords: {e}")

class PasswordManagerCLI:
    """Command-line interface for password manager."""
    
    def __init__(self):
        self.manager = PasswordManager()
        self.unlocked = False
        self.commands = {
            'unlock': self.unlock_command,
            'lock': self.lock_command,
            'add': self.add_command,
            'get': self.get_command,
            'update': self.update_command,
            'delete': self.delete_command,
            'list': self.list_command,
            'search': self.search_command,
            'generate': self.generate_command,
            'check': self.check_command,
            'export': self.export_command,
            'help': self.help_command,
            'exit': self.exit_command
        }
    
    def unlock_command(self):
        """Unlock password manager with master password."""
        if self.unlocked:
            print("Already unlocked")
            return
        
        master_password = input("Enter master password: ").strip()
        if not master_password:
            print("Master password is required")
            return
        
        self.manager.set_master_password(master_password)
        self.manager.load_passwords()
        self.unlocked = True
        print("Password manager unlocked")
    
    def lock_command(self):
        """Lock password manager."""
        if not self.unlocked:
            print("Already locked")
            return
        
        self.manager.master_key = None
        self.manager.cipher = None
        self.unlocked = False
        print("Password manager locked")
    
    def add_command(self):
        """Add a new password."""
        if not self.unlocked:
            print("Please unlock the password manager first")
            return
        
        service = input("Service name: ").strip()
        if not service:
            print("Service name is required")
            return
        
        username = input("Username: ").strip()
        if not username:
            print("Username is required")
            return
        
        print("Password (leave blank to auto-generate):")
        password = input("Password: ").strip()
        
        if not password:
            password = self.manager.generate_strong_password()
            print(f"Generated password: {password}")
        
        notes = input("Notes [optional]: ").strip()
        
        self.manager.add_password(service, username, password, notes)
    
    def get_command(self):
        """Get password for a service."""
        if not self.unlocked:
            print("Please unlock the password manager first")
            return
        
        service = input("Service name: ").strip()
        if not service:
            print("Service name is required")
            return
        
        entry = self.manager.get_password(service)
        if entry:
            print(f"\n=== Password for {service} ===")
            print(f"Username: {entry['username']}")
            print(f"Password: {entry['password']}")
            print(f"Notes: {entry['notes']}")
            print(f"Created: {entry['created_at']}")
            print(f"Updated: {entry['updated_at']}")
            print("="*40)
    
    def update_command(self):
        """Update an existing password."""
        if not self.unlocked:
            print("Please unlock the password manager first")
            return
        
        service = input("Service name: ").strip()
        if not service:
            print("Service name is required")
            return
        
        username = input("New username [press Enter to keep current]: ").strip()
        password = input("New password [press Enter to keep current]: ").strip()
        notes = input("New notes [press Enter to keep current]: ").strip()
        
        self.manager.update_password(
            service,
            username if username else None,
            password if password else None,
            notes if notes else None
        )
    
    def delete_command(self):
        """Delete a password."""
        if not self.unlocked:
            print("Please unlock the password manager first")
            return
        
        service = input("Service name: ").strip()
        if not service:
            print("Service name is required")
            return
        
        confirm = input(f"Delete password for '{service}'? (y/n): ").strip().lower()
        if confirm == 'y':
            self.manager.delete_password(service)
    
    def list_command(self):
        """List all services."""
        if not self.unlocked:
            print("Please unlock the password manager first")
            return
        
        services = self.manager.list_services()
        if services:
            print(f"\n=== Stored Services ({len(services)}) ===")
            for i, service in enumerate(services, 1):
                entry = self.manager.passwords[service]
                print(f"{i}. {service} ({entry['username']})")
            print("="*40)
    
    def search_command(self):
        """Search for passwords."""
        if not self.unlocked:
            print("Please unlock the password manager first")
            return
        
        query = input("Search query: ").strip()
        if not query:
            print("Search query is required")
            return
        
        results = self.manager.search_passwords(query)
        if results:
            print(f"\n=== Search Results ({len(results)}) ===")
            for service, entry in results:
                print(f"Service: {service}")
                print(f"Username: {entry['username']}")
                print("-"*40)
        else:
            print("No results found")
    
    def generate_command(self):
        """Generate a strong password."""
        length = input("Password length [16]: ").strip()
        length = int(length) if length else 16
        
        include_symbols = input("Include symbols? (y/n) [y]: ").strip().lower()
        include_symbols = include_symbols != 'n'
        
        password = self.manager.generate_strong_password(length, include_symbols)
        print(f"Generated password: {password}")
        
        # Check strength
        strength = self.manager.check_password_strength(password)
        print(f"Strength: {strength['strength']}")
    
    def check_command(self):
        """Check password strength."""
        password = input("Enter password to check: ").strip()
        if not password:
            print("Password is required")
            return
        
        strength = self.manager.check_password_strength(password)
        print(f"\nStrength: {strength['strength']} (Score: {strength['score']}/5)")
        
        if strength['feedback']:
            print("Suggestions:")
            for suggestion in strength['feedback']:
                print(f"  - {suggestion}")
    
    def export_command(self):
        """Export passwords."""
        if not self.unlocked:
            print("Please unlock the password manager first")
            return
        
        filename = input("Export filename [passwords_export.json]: ").strip()
        if not filename:
            filename = "passwords_export.json"
        
        print("Format (json/csv):")
        format = input("Format [json]: ").strip().lower()
        if format not in ['json', 'csv']:
            format = 'json'
        
        confirm = input("WARNING: Exported file will be unencrypted. Continue? (y/n): ").strip().lower()
        if confirm == 'y':
            self.manager.export_passwords(filename, format)
    
    def help_command(self):
        """Show help information."""
        print("\n=== Password Manager Help ===")
        print("Available commands:")
        for cmd, desc in self.commands.items():
            if cmd != 'help':
                print(f"  {cmd:<10} - {desc.__doc__}")
        print("\nSecurity:")
        print("  unlock    - Unlock with master password")
        print("  lock      - Lock password manager")
        print("\nPassword Management:")
        print("  add       - Add new password")
        print("  get       - Get password for service")
        print("  update    - Update existing password")
        print("  delete    - Delete password")
        print("  list      - List all services")
        print("  search    - Search passwords")
        print("\nUtilities:")
        print("  generate  - Generate strong password")
        print("  check     - Check password strength")
        print("  export    - Export passwords (unencrypted)")
    
    def exit_command(self):
        """Exit the application."""
        if self.unlocked:
            self.lock_command()
        print("\nGoodbye!")
        return True
    
    def run(self):
        """Run the password manager application."""
        print("=== Password Manager ===")
        print("Type 'help' for available commands")
        print("Use 'unlock' to access your passwords")
        
        while True:
            try:
                status = "[UNLOCKED]" if self.unlocked else "[LOCKED]"
                command = input(f"\nPassword Manager {status}> ").strip().lower()
                
                if command in self.commands:
                    should_exit = self.commands[command]()
                    if should_exit:
                        break
                else:
                    print(f"Unknown command: {command}")
                    print("Type 'help' for available commands")
            
            except KeyboardInterrupt:
                print("\n\nGoodbye!")
                break
            except EOFError:
                print("\n\nGoodbye!")
                break

def base64_url_encode(data):
    """Base64 URL-safe encoding."""
    import base64
    return base64.urlsafe_b64encode(data)

if __name__ == "__main__":
    # Run password manager demo
    print("=== Password Manager Demo ===")
    
    # Note: This demo uses a temporary file and doesn't require actual encryption
    # In production, you would use the cryptography package properly
    
    # Create a simple demo version without actual encryption
    class SimplePasswordManager:
        """Simplified password manager for demo purposes."""
        
        def __init__(self):
            self.passwords = {}
        
        def add_password(self, service, username, password, notes=""):
            entry = {
                'username': username,
                'password': password,
                'notes': notes,
                'created_at': datetime.now().isoformat()
            }
            self.passwords[service] = entry
            print(f"Added password for: {service}")
        
        def get_password(self, service):
            return self.passwords.get(service)
        
        def generate_strong_password(self, length=16):
            alphabet = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*"
            return ''.join(secrets.choice(alphabet) for _ in range(length))
        
        def check_password_strength(self, password):
            score = 0
            feedback = []
            
            if len(password) >= 12:
                score += 2
            elif len(password) >= 8:
                score += 1
            else:
                feedback.append("Password is too short")
            
            if any(c.islower() for c in password):
                score += 1
            else:
                feedback.append("Add lowercase letters")
            
            if any(c.isupper() for c in password):
                score += 1
            else:
                feedback.append("Add uppercase letters")
            
            if any(c.isdigit() for c in password):
                score += 1
            else:
                feedback.append("Add numbers")
            
            if any(c in "!@#$%^&*" for c in password):
                score += 1
            else:
                feedback.append("Add special characters")
            
            if score >= 5:
                strength = "Strong"
            elif score >= 3:
                strength = "Medium"
            else:
                strength = "Weak"
            
            return {'strength': strength, 'score': score, 'feedback': feedback}
    
    # Demo operations
    manager = SimplePasswordManager()
    
    print("\n--- Adding Passwords ---")
    manager.add_password("Gmail", "user@gmail.com", "MyGmailPassword123!", "Personal email")
    manager.add_password("GitHub", "developer", "GitHubPass456!", "Development account")
    manager.add_password("Netflix", "moviefan", "NetflixPass789!", "Entertainment")
    
    print("\n--- Retrieving Passwords ---")
    gmail_entry = manager.get_password("Gmail")
    if gmail_entry:
        print(f"Gmail: {gmail_entry['username']}")
    
    print("\n--- Password Generation ---")
    new_password = manager.generate_strong_password(16)
    print(f"Generated password: {new_password}")
    
    print("\n--- Password Strength Check ---")
    weak_pass = "password"
    medium_pass = "Password123"
    strong_pass = "Str0ng!P@ssw0rd"
    
    for pwd in [weak_pass, medium_pass, strong_pass]:
        strength = manager.check_password_strength(pwd)
        print(f"'{pwd}': {strength['strength']} (Score: {strength['score']}/5)")
        if strength['feedback']:
            print(f"  Suggestions: {', '.join(strength['feedback'])}")
    
    print("\n--- Demo Complete ---")
    print("Note: This is a simplified demo. The full implementation uses")
    print("proper encryption with the cryptography package for security.")
