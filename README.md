# Smart Grocery List App

A menu-driven grocery list application developed using Python and SQLite. The program allows users to manage grocery items, track purchased items, and automatically save their grocery list between sessions using a relational database.

## Features

- Add grocery items to a list
- View a numbered and formatted grocery list
- Remove items using case-insensitive matching
- Mark grocery items as checked
- Display visual checkmarks beside purchased items
- Clear all checked items while retaining unchecked items
- Automatically create and connect to a SQLite database
- Maintain persistent data between sessions
- Handle empty lists, nonexistent items, and invalid menu selections
- Use parameterized SQL queries for secure database interactions

## Technologies Used

- Python
- SQL
- SQLite
- Python sqlite3 module
- Visual Studio Code
- GitHub

## How to Run

1. Make sure Python 3 is installed.
2. Download `grocery_app_sqlite.py` from this repository.
3. Run the program using the following command:

   `python grocery_app_sqlite.py`

4. The SQLite database will automatically be created when the program runs.
5. Follow the on-screen menu to manage your grocery list.
6. Select Exit to close the application and database connection.

All database changes are saved automatically as items are added, updated, or removed.

## Database Design

The application uses a SQLite database containing a `grocery_items` table with the following columns:

| Column | Data Type | Purpose |
|---|---|---|
| item_id | INTEGER | Unique primary key |
| name | TEXT | Grocery item name |
| quantity | INTEGER | Item quantity (currently defaults to 1) |
| checked | INTEGER | Checked or unchecked status |

The application implements all four CRUD operations:

- **Create (INSERT):** Add grocery items
- **Read (SELECT):** Retrieve and display grocery items
- **Update (UPDATE):** Mark items as checked
- **Delete (DELETE):** Remove individual items or clear checked items

## Project Development

The original version of this application used text-file storage
