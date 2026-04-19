"""
Contact Book Manager
===================

A simple contact book application that stores and manages contacts.
Demonstrates classes, file handling, and data validation.

Features:
- Add, update, delete contacts
- Search contacts
- Data validation
- JSON persistence
"""

import json
import os
import re

class Contact:
    """Individual contact."""
    
    def __init__(self, name, phone, email, address=""):
        self.name = name
        self.phone = phone
        self.email = email
        self.address = address
        self.created_at = self._get_timestamp()
    
    def _get_timestamp(self):
        """Get current timestamp."""
        import datetime
        return datetime.datetime.now().isoformat()
    
    def to_dict(self):
        """Convert contact to dictionary."""
        return {
            'name': self.name,
            'phone': self.phone,
            'email': self.email,
            'address': self.address,
            'created_at': self.created_at
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create contact from dictionary."""
        contact = cls(data['name'], data['phone'], data['email'], data.get('address', ''))
        contact.created_at = data['created_at']
        return contact
    
    def __str__(self):
        return f"{self.name} - {self.phone} - {self.email}"

class ContactBook:
    """Contact book manager."""
    
    def __init__(self, filename="contacts.json"):
        self.filename = filename
        self.contacts = {}
        self.load_contacts()
    
    def add_contact(self, name, phone, email, address=""):
        """Add a new contact."""
        if name in self.contacts:
            print(f"Contact '{name}' already exists!")
            return False
        
        if not self._validate_email(email):
            print("Invalid email format!")
            return False
        
        if not self._validate_phone(phone):
            print("Invalid phone format!")
            return False
        
        contact = Contact(name, phone, email, address)
        self.contacts[name] = contact
        self.save_contacts()
        print(f"Contact '{name}' added successfully!")
        return True
    
    def remove_contact(self, name):
        """Remove a contact."""
        if name in self.contacts:
            del self.contacts[name]
            self.save_contacts()
            print(f"Contact '{name}' removed successfully!")
            return True
        else:
            print(f"Contact '{name}' not found!")
            return False
    
    def update_contact(self, name, **kwargs):
        """Update contact information."""
        if name not in self.contacts:
            print(f"Contact '{name}' not found!")
            return False
        
        contact = self.contacts[name]
        
        for key, value in kwargs.items():
            if hasattr(contact, key):
                if key == 'email' and not self._validate_email(value):
                    print("Invalid email format!")
                    continue
                if key == 'phone' and not self._validate_phone(value):
                    print("Invalid phone format!")
                    continue
                setattr(contact, key, value)
        
        self.save_contacts()
        print(f"Contact '{name}' updated successfully!")
        return True
    
    def search_contacts(self, query):
        """Search contacts by name, phone, or email."""
        results = []
        query_lower = query.lower()
        
        for contact in self.contacts.values():
            if (query_lower in contact.name.lower() or 
                query_lower in contact.phone.lower() or 
                query_lower in contact.email.lower()):
                results.append(contact)
        
        return results
    
    def list_contacts(self):
        """List all contacts."""
        if not self.contacts:
            print("No contacts found!")
            return []
        
        return sorted(self.contacts.values(), key=lambda x: x.name)
    
    def _validate_email(self, email):
        """Validate email format."""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    def _validate_phone(self, phone):
        """Validate phone format."""
        pattern = r'^[\d\s\-\(\)]+$'
        return re.match(pattern, phone) is not None and len(re.sub(r'\D', '', phone)) >= 10
    
    def save_contacts(self):
        """Save contacts to file."""
        data = {name: contact.to_dict() for name, contact in self.contacts.items()}
        with open(self.filename, 'w') as file:
            json.dump(data, file, indent=2)
    
    def load_contacts(self):
        """Load contacts from file."""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as file:
                    data = json.load(file)
                    self.contacts = {name: Contact.from_dict(contact_data) 
                                  for name, contact_data in data.items()}
            except (json.JSONDecodeError, KeyError):
                print("Error loading contacts file!")
                self.contacts = {}
        else:
            self.contacts = {}

def main():
    """Main function to run the contact book."""
    contact_book = ContactBook()
    
    # Add sample contacts
    contact_book.add_contact("Alice Johnson", "555-123-4567", "alice@email.com", "123 Main St")
    contact_book.add_contact("Bob Smith", "555-987-6543", "bob@email.com", "456 Oak Ave")
    contact_book.add_contact("Charlie Brown", "555-555-5555", "charlie@email.com")
    
    # List all contacts
    print("\nAll contacts:")
    for contact in contact_book.list_contacts():
        print(f"  {contact}")
    
    # Search contacts
    print("\nSearch results for 'alice':")
    results = contact_book.search_contacts("alice")
    for contact in results:
        print(f"  {contact}")
    
    # Update contact
    contact_book.update_contact("Alice Johnson", phone="555-999-8888")
    
    # Show updated contact
    print(f"\nUpdated Alice: {contact_book.contacts['Alice Johnson']}")
    
    # Remove contact
    contact_book.remove_contact("Bob Smith")
    
    # Final list
    print(f"\nFinal contact list ({len(contact_book.contacts)} contacts):")
    for contact in contact_book.list_contacts():
        print(f"  {contact}")

if __name__ == "__main__":
    main()
