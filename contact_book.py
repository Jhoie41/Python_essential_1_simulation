print("----- Contact Book Application -----")

#Dictionary to store contact
contacts={}

# Function to add a new contact
def add_contact(contacts):
    name = input("Enter contact name: ").strip()

    if not name:
        print("Error: Name cannot be empty.")
        return

#Ensure that a name can only exist once
    if name in contacts:
        print("This contact already exists!")
        return

    phone = input("Enter phone number: ").strip()
    if not phone.isdigit() or len(phone) < 7:
        print("Invalid phone number. Enter at least 7 digits.")
        return

#key is the contact name and the value is the phone number 
    contacts[name] = phone
    print(f"Contact {name} added successfully!")

# Function to view all contact
def view_contacts(contacts):
    #If there are no contacts, print a message saying the contact list is empty.
    if not contacts:
        print("Your contact list is empty.")
    else:
        print("\n--- All Contacts ---")
#Display a list of all contacts currently stored, showing each contact’s name and phone number
        for name, phone in sorted(contacts.items()):
            print(f"Name: {name} | Phone: {phone}")

# Function to search for a contact
def search_contact(contacts):
    # Ask the user for a name (or part of a name) to search
    search_name = input("Enter name to search: ").strip().lower()

    found = False
# Display any contacts that match
    for name, phone in contacts.items():
        if search_name in name.lower():
            print(f"Name: {name} | Phone: {phone}")
            found = True
#if nhot found inform the user
    if not found:
        print("Contact not found.")

# Function to delete a contact

def delete_contact(contacts):
   ## Ask the user for the name of the contact to delete. 
    name = input("Enter the name of the contact to delete: ").strip()
#If the contact exists, remove it from the list and confirm deletion
    if name in contacts:
        del contacts[name]
        print(f"Contact {name} deleted successfully!")
    else:
        print("Contact does not exist.")

#Main Program
# The program should use a loop to show the menu after each action (except exit). 
# The menu can be text-based

while True:

    print("\n===== CONTACT BOOK MENU =====")
    print("1. Add New Contact")
    print("2. View All Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    try:
        choice = int(input("Enter your choice (1-5): "))

        if choice == 1:
            add_contact(contacts)

        elif choice == 2:
            view_contacts(contacts)

        elif choice == 3:
            search_contact(contacts)

        elif choice == 4:
            delete_contact(contacts)

        elif choice == 5:
            print("Thank you for using Contact Book. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

    except ValueError:
        print("Invalid input. Please enter a number.")





