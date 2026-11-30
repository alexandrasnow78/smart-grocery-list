import sqlite3
conn = sqlite3.connect("grocery.db")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS grocery_items (
        item_id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        quantity INTEGER NOT NULL DEFAULT 1,
        checked INTEGER NOT NULL DEFAULT 0
        )
        """)
conn.commit()

print("Welcome to the Smart Grocery App!\n\nWhat would you like to do?")

def show_menu():
    action = input("\n1. Add an item\n2. View your grocery list\n3. Remove an item\n4. Mark an item as checked\n5. Clear checked items\n6. Exit\n\nEnter your choice: ")
    return action

def add_item():
    new_item = input("\nWhat grocery item would you like to add to your list? ")
    cursor.execute("INSERT INTO grocery_items (name) VALUES (?)", (new_item,))
    conn.commit()
    print(f"Item added to the list: {new_item}")

def view_list():
    cursor.execute("SELECT name, checked FROM grocery_items")
    items = cursor.fetchall()
    if items == []:
        print("Your list is empty!\n")
    else:
        print("\n=====YOUR GROCERY LIST=====")
        for number, item in enumerate(items, start =1):
            if item[1] == 1:
                status = "[✓]"
            else:
                status = "[ ]"
            print(f"\n{number}. {status} {item[0]}")
        print("\n===========================")

def remove_item():
    cursor.execute("SELECT name FROM grocery_items")
    items = cursor.fetchall()

    if items == []:
        print("Your list is empty! Nothing to remove.\n")
    else:
        item_to_remove = input("Which item would you like to remove from your list? ")
        cursor.execute("DELETE FROM grocery_items WHERE LOWER(name) = LOWER(?)", (item_to_remove,))
        conn.commit()

        if cursor.rowcount > 0:
            print(f"Item removed from the list: {item_to_remove}")
        else:
           print(f"{item_to_remove} is not in your grocery list.") 

def mark_item():
    cursor.execute("SELECT name FROM grocery_items")
    items = cursor.fetchall()

    if items == []:
        print("Your list is empty!  Nothing to mark.")
    else:
        item_to_mark = input("\nWhich item on your list would you like to check off? ")
        cursor.execute("UPDATE grocery_items SET checked = 1 WHERE LOWER(name) = LOWER(?)", (item_to_mark,))
        conn.commit()

        if cursor.rowcount > 0:
            print(f"Item was checked off: {item_to_mark}")
        else:
           print(f"{item_to_mark} is not in your grocery list.")

def clear_checked():
    cursor.execute("DELETE FROM grocery_items WHERE checked = 1")
    conn.commit()

    if cursor.rowcount > 0:
        print(f"{cursor.rowcount} checked items cleared from your grocery list.")
    else:
        print("There are no checked items to clear.")


while True:
    action = show_menu()

    if action == "1":
        add_item()
    elif action == "2":
        view_list()
    elif action == "3":
        remove_item()
    elif action == "4":
        mark_item()
    elif action == "5":
        clear_checked()
    elif action == "6":
        #Close the database connection before leaving
        conn.close()
        print("Exiting the Smart Grocery App. Goodbye!")
        break
    else:
        print("Invalid option. Please choose '1', '2', '3', '4', '5', or '6'.")