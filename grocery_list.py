# Student Name: Amaney Ibrahim
# Course: CMP 131
# Weeks: 13 and 14
# Lab: 1
# Assignment: Grocery List Manager
# Date: 12/10/2026

# Main function
def main():

    print("GROCERY LIST MANAGER")

    # Create an empty grocery list
    grocery_list = []
    choice = ""

    # Repeat the menu until the user selects 4
    while choice != "4":

        print("\n1. Add an item")
        print("2. View the list")
        print("3. Remove an item")
        print("4. Exit")

        # Get user's menu choice
        choice = input("\nEnter your choice: ").strip()

        # Add an item to the list
        if choice == "1":
            item = input("Enter a grocery item: ").strip()

            if item == "":
                print("Error: Item cannot be empty.")
            else:
                grocery_list.append(item)
                print(item, "was added to the grocery list.")

        # View and number the grocery items
        elif choice == "2":

            if len(grocery_list) == 0:
                print("The grocery list is currently empty.")
            else:
                print("\nGROCERY LIST")

                number = 1

                for item in grocery_list:
                    print(str(number) + ".", item)
                    number = number + 1

        # Remove an item from the list
        elif choice == "3":

            if len(grocery_list) == 0:
                print("The grocery list is empty. There are no items to remove.")
            else:
                print("\nGROCERY LIST")

                number = 1

                for item in grocery_list:
                    print(str(number) + ".", item)
                    number = number + 1

                item_number = input("Enter the item number to remove: ").strip()

                # Validate the item number
                if item_number.isdecimal():
                    item_number = int(item_number)

                    if 1 <= item_number <= len(grocery_list):
                        removed_item = grocery_list[item_number - 1]
                        del grocery_list[item_number - 1]
                        print(removed_item, "was removed from the grocery list.")
                    else:
                        print("Invalid item number.")
                else:
                    print("Invalid item number. Enter a valid number.")

        # Exit the program
        elif choice == "4":
            print("Thank you for using the Grocery List Manager.")

        # Handle invalid menu choices
        else:
            print("Invalid menu selection. Please enter a number from 1 through 4.")

# Start the program
main()