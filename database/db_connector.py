import os
from sqlalchemy import create_engine, inspect
from sqlalchemy.exc import SQLAlchemyError


class DatabaseConnector:

    def __init__(self):
        self.engine = None

    def connect(self, database_url):
        try:
            self.engine = create_engine(database_url)

            # Test database connection
            with self.engine.connect():
                print("Database connected successfully!")

            return True

        except SQLAlchemyError as e:
            print("Database connection failed:", e)
            return False

    def get_tables(self):
        if self.engine is None:
            return []

        inspector = inspect(self.engine)
        return inspector.get_table_names()

    def get_schema(self):
        if self.engine is None:
            return {}

        inspector = inspect(self.engine)
        schema = {}

        for table in inspector.get_table_names():
            columns = inspector.get_columns(table)

            schema[table] = [
                {
                    "column": column["name"],
                    "type": str(column["type"])
                }
                for column in columns
            ]

        return schema

    def close(self):
        if self.engine:
            self.engine.dispose()
            self.engine = None
    def connect_sqlite(self, database_path):

        if not os.path.isfile(database_path):
            print("Database file does not exist!")
            return False

        database_url = f"sqlite:///{os.path.abspath(database_path)}"

        return self.connect(database_url)

    def connect_mysql(self, username, password, host, port, database):

        database_url = (
            f"mysql+pymysql://{username}:{password}"
            f"@{host}:{port}/{database}"
        )

        return self.connect(database_url)
