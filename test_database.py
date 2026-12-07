from database.db_connector import DatabaseConnector

db = DatabaseConnector()

# Ask user for SQLite database file path
database_path = input("Enter SQLite database path: ")

# Connect to the selected database
if db.connect_sqlite(database_path):

    print("\nTables:")
    print(db.get_tables())

    print("\nSchema:")
    print(db.get_schema())

    db.close()