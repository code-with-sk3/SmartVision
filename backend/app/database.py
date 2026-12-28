
import os

from pathlib import Path
from dotenv import load_dotenv
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure


# Locate project root
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Load environment variables
load_dotenv(PROJECT_ROOT / ".env")

# MongoDB configuration
MONGO_URI = os.getenv(
    "MONGO_URI",
    "mongodb://127.0.0.1:27017"
)

DATABASE_NAME = "smartvision"

# Create MongoDB client
client = MongoClient(
    MONGO_URI,
    serverSelectionTimeoutMS=5000
)

# Select database
db = client[DATABASE_NAME]


def test_connection():

    try:
        # Check MongoDB connection
        client.admin.command("ping")

        print("MongoDB connected successfully!")
        print("Database:", DATABASE_NAME)

        return True

    except ConnectionFailure as error:

        print("MongoDB connection failed!")
        print("Error:", error)

        return False


if __name__ == "__main__":
    test_connection()
