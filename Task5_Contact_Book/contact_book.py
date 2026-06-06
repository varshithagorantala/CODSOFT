import json
import os

FILE_NAME = "contacts.json"

# Load contacts from file
def load_contacts():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

# Save contacts to file
def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)

# Add contact
def add_contact(contacts):
    print("\n--- ADD NEW CONTACT ---")
    name = input("Name: ")
    phone = input("Phone Number: ")
    email = input("Email: ")
    address = input("Address: ")

    contacts.append({
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    })

    save_contacts(contacts)
    print("✅ Contact added successfully!")

# View contacts
def view_contacts(contacts):
    print("\n--- CONTACT LIST ---")
    if not contacts:
        print("No contacts found.")
        return

    for i, c in enumerate(contacts, start=1):
        print(f"{i}. {c['name']} - {c['phone']}")

# Search contact
def search_contact(contacts):
    print("\n--- SEARCH CONTACT ---")
    query = input("Enter name or phone number: ").lower()

    found = False
    for c in contacts:
        if query in c["name"].lower() or query in c["phone"]:
            print("\nContact Found:")
            print("Name    :", c["name"])
            print("Phone   :", c["phone"])
            print("Email   :", c["email"])
            print("Address :", c["address"])
            found = True

    if not found:
        print("❌ No matching contact found.")

# Update contact
def update_contact(contacts):
    view_contacts(contacts)
    try:
        index = int(input("\nEnter contact number to update: "))
        if 1 <= index <= len(contacts):
            print("\nLeave blank if you don't want to change a field.")

            name = input("New Name: ")
            phone = input("New Phone: ")
            email = input("New Email: ")
            address = input("New Address: ")

            if name:
                contacts[index - 1]["name"] = name
            if phone:
                contacts[index - 1]["phone"] = phone
            if email:
                contacts[index - 1]["email"] = email
            if address:
                contacts[index - 1]["address"] = address

            save_contacts(contacts)
            print("✅ Contact updated successfully!")
        else:
            print("❌ Invalid selection.")
    except ValueError:
        print("❌ Please enter a valid number.")

# Delete contact
def delete_contact(contacts):
    view_contacts(contacts)
    try:
        index = int(input("\nEnter contact number to delete: "))
        if 1 <= index <= len(contacts):
            removed = contacts.pop(index - 1)
            save_contacts(contacts)
            print(f"🗑️ Deleted contact: {removed['name']}")
        else:
            print("❌ Invalid selection.")
    except ValueError:
        print("❌ Please enter a valid number.")

# Main menu
def main():
    contacts = load_contacts()

    while True:
        print("\n" + "=" * 40)
        print("📒 CONTACT BOOK APPLICATION")
        print("=" * 40)
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            search_contact(contacts)
        elif choice == "4":
            update_contact(contacts)
        elif choice == "5":
            delete_contact(contacts)
        elif choice == "6":
            print("👋 Exiting Contact Book. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Try again.")

if __name__ == "__main__":
    main()