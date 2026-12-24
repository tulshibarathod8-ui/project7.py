
import os
from datetime import datetime


class JournalManager:

    def __init__(self):
        self.filename = "journal.txt"


    def add_entry(self):
        try:
            entry = input("Enter your journal entry: ")

            date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            try:
                with open(self.filename, "x") as file:
                    file.write("[" + date + "]\n")
                    file.write(entry + "\n\n")

            except FileExistsError:
                with open(self.filename, "a") as file:
                    file.write("[" + date + "]\n")
                    file.write(entry + "\n\n")

            print("Entry added successfully!")

        except PermissionError:
            print("Permission denied!")

        except OSError as e:
            print("Error:", e)


    def view_entries(self):
        try:
            with open(self.filename, "r") as file:
                content = file.read()

                if content:
                    print("\nYour Journal Entries:")
                    print("------------------------------")
                    print(content)
                else:
                    print("No journal entries found. Start by adding a new entry!")

        except FileNotFoundError:
            print("Error: The journal file does not exist. Please add a new entry first.")

        except PermissionError:
            print("Permission denied!")

        except OSError as e:
            print("Error:", e)

    def search_entry(self):
        keyword = input("Enter a keyword or date to search: ")

        try:
            with open(self.filename, "r") as file:
                content = file.read()

                entries = content.strip().split("\n\n")

                found = False

                for entry in entries:
                    if keyword.lower() in entry.lower():

                        if not found:
                            print("\nMatching Entries:")
                            print("------------------------------")

                        print(entry)
                        found = True

                if not found:
                    print("No entries were found for the keyword:", keyword)

        except FileNotFoundError:
            print("Error: The journal file does not exist. Please add a new entry first.")

        except PermissionError:
            print("Permission denied!")

        except OSError as e:
            print("Error:", e)

    def delete_entries(self):
        if not os.path.exists(self.filename):
            print("No journal entries to delete.")
            return

        confirm = input("Are you sure you want to delete all entries? (yes/no): ")

        if confirm.lower() == "yes":
            try:
                os.remove(self.filename)
                print("All journal entries have been deleted.")

            except PermissionError:
                print("Permission denied!")

            except OSError as e:
                print("Error:", e)

        else:
            print("Delete cancelled.")


    def menu(self):
        print("Welcome to Personal Journal Manager!")

        while True:
            print("\nPlease select an option:")
            print("1. Add a New Entry")
            print("2. View All Entries")
            print("3. Search for an Entry")
            print("4. Delete All Entries")
            print("5. Exit")

            try:
                choice = int(input("Enter your choice: "))

                if choice == 1:
                    self.add_entry()

                elif choice == 2:
                    self.view_entries()

                elif choice == 3:
                    self.search_entry()

                elif choice == 4:
                    self.delete_entries()

                elif choice == 5:
                    print("Thank you for using Personal Journal Manager. Goodbye!")
                    break

                else:
                    print("Invalid option. Please select a valid option from the menu.")

            except ValueError:
                print("Invalid input. Please enter a valid number.")


journal = JournalManager()


journal.menu()

