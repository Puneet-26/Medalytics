import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

class MongoDB:
    client: MongoClient = None
    db_name: str = None

    @classmethod
    def connect(cls):
        mongo_uri = os.getenv("MONGO_URI")
        if not mongo_uri:
            raise ValueError("MONGO_URI not found in environment variables")
        
        # Extract DB name from URI or use default
        # Example URI: mongodb+srv://user:pass@cluster.mongodb.net/dbname?options
        cls.client = MongoClient(mongo_uri)
        
        # Determine database name
        # If the URI contains a database name (after the Slash), use it.
        # Otherwise default to 'medalytics'
        try:
            cls.db_name = cls.client.get_database().name
        except:
            cls.db_name = "medalytics"
        
        print(f"Connected to MongoDB: {cls.db_name}")

    @classmethod
    def disconnect(cls):
        if cls.client:
            cls.client.close()
            print("Disconnected from MongoDB")

    @classmethod
    def get_db(cls):
        return cls.client[cls.db_name]

def get_db():
    """Dependency for FastAPI routes"""
    return MongoDB.get_db()
