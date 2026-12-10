from pymongo import MongoClient
from pymongo.errors import ConnectionFailure

# Replace with your connection string
CONNECTION_STRING = "mongodb://localhost:27017/"

def connect_to_mongo():
    try:
        client = MongoClient(CONNECTION_STRING)
        client.admin.command('ping')
        print("Successfully connected to MongoDB!")
        return client
    except ConnectionFailure as e:
        print(f"Could not connect to MongoDB: {e}")
        return None

if __name__ == "__main__":
    client = connect_to_mongo()
    if client:
        db = client["my_database"]
        collection = db["my_collection"]
        collection.insert_one({"name": "Example", "type": "Test"})
        print("Document inserted successfully.")
        client.close()
