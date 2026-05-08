from backend.db.database import Base, engine
from backend.models.transaction import Transaction

def init_db():
    print("Creating database...")
    Base.metadata.create_all(bind=engine)
    print("Database created successfully!")

if __name__ == "__main__":
    init_db()
    