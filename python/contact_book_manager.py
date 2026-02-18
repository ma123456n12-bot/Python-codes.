def add_contact(contacts):
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    contacts[name] = phone
    print("Contact added successfully!\n")


def search_contact(contacts):
    name = input("Enter name to search: ")
    if name in contacts:
        print(f"{name}'s number is {contacts[name]}\n")
    else:
        print("Contact not found.\n")


def display_contacts(contacts):
    if not contacts:
        print("No contacts available.\n")
    else:
        print("\n--- Contact List ---")
        for name, phone in contacts.items():
            print(f"{name} : {phone}")
        print()


contacts = {}

while True:
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Display Contacts")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_contact(contacts)
    elif choice == "2":
        search_contact(contacts)
    elif choice == "3":
        display_contacts(contacts)
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid option.\n")
