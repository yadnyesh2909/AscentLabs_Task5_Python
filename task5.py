
from datetime import date

# Add a new entry
def add_entry():
    entry = input("Write your thoughts: ")

    file = open("diary.txt", "a")
    file.write(str(date.today()) + "\n" + entry + "\n---\n")
    file.close()

    print("Entry saved successfully!")


# View all entries
def view_entries():
    file = open("diary.txt", "r")
    print("\nYour Diary:\n")
    print(file.read())
    file.close()


# Search an entry
def search_entry():
    keyword = input("Enter keyword: ").lower()

    file = open("diary.txt", "r")
    entries = file.read().split("---")
    file.close()

    for entry in entries:
        if keyword in entry.lower():
            print(entry)


# Main menu
while True:
    print("\n1. Add Entry")
    print("2. View Entries")
    print("3. Search Entry")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_entry()

    elif choice == "2":
        view_entries()

    elif choice == "3":
        search_entry()

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")
