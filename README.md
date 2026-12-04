# Contact Book Application

A beginner-friendly, menu-driven Python contact book. It stores contact names and phone numbers in a dictionary.

## Files in this repository

- `contact_book.py` — the Python application.
- `Example_interaction.txt` — a sample console run demonstrating the required features.
- `README.md` — project overview and explanation.

## How to run the program

1. Make sure Python 3 is installed.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Run:

```bash
python contact_book.py
```

If your system uses the `python3` command, run `python3 contact_book.py` instead.

## Features

1. Add a contact, with duplicate-name prevention.
2. View all contacts in alphabetical order.
3. Search by a full or partial name.
4. Delete a contact by its exact name.
5. Exit the program.
6. Validate menu choices and phone numbers.

Phone numbers are accepted when they contain only digits and have at least seven digits. Contacts are stored in memory, so they are cleared when the program closes.

## Program structure and data flow

The program uses a dictionary named `contacts`. Each contact name is a key, and its phone number is the value. Since dictionary keys are unique, the program checks whether a name already exists before adding it.

Each main feature has its own function:

- `add_contact(contacts)` asks for a name and phone number, validates the input, checks for duplicates, and adds the contact.
- `view_contacts(contacts)` checks whether the dictionary is empty and, if not, displays contacts alphabetically.
- `search_contact(contacts)` searches case-insensitively and supports partial-name matches.
- `delete_contact(contacts)` removes a contact when the exact name exists.
- `main()` repeatedly displays the menu, converts the user's choice to an integer, and calls the appropriate function.

The same dictionary is passed to the feature functions, so changes made by adding or deleting contacts are available to the other functions. A `while` loop keeps the menu running until the user chooses Exit. A `try/except` block catches `ValueError` if the menu input cannot be converted to an integer.

## Challenges and solutions

One challenge was preventing duplicate contacts. I solved this by checking `if name in contacts` before adding a new entry. Another challenge was allowing users to search with only part of a name, so I used the `in` operator and converted both strings to lowercase. I also added input validation for empty names and phone numbers, and used exception handling so invalid menu input does not crash the program.

## Example interaction

See example_interaction.txt for a sample run showing two contacts being added, a duplicate attempt, viewing contacts, a partial search, an unsuccessful deletion, deleting a contact, exiting and invalid selction.
