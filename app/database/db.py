from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker


class Database:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Database, cls).__new__(cls)
        return cls._instance

    def __init__(self):
        if not hasattr(self, "engine"):
            self.database_url = "sqlite:///campushub.db"

            self.engine = create_engine(
                self.database_url,
                echo=False
            )

            self.Base = declarative_base()

            self.SessionLocal = sessionmaker(
                bind=self.engine,
                autoflush=False,
                autocommit=False
            )


# One shared database instance
database = Database()

engine = database.engine
Base = database.Base
SessionLocal = database.SessionLocal


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()