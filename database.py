from pymongo import MongoClient
from config import MONGODB_URI, DATABASE_NAME, COLLECTION_NAME

class Database:
    def __init__(self):
        self.client = MongoClient(MONGODB_URI)
        self.db = self.client[DATABASE_NAME]
        self.collection = self.db[COLLECTION_NAME]
    
    def user_exists(self, username):
        return bool(self.collection.find_one({"username": username}))
    
    def add_user(self, username, password_hash):
        user_data = {
            "username": username,
            "password_hash": password_hash
        }
        self.collection.insert_one(user_data)
    
    def verify_user(self, username, password_hash):
        user = self.collection.find_one({
            "username": username,
            "password_hash": password_hash
        })
        return bool(user)
    
    def close(self):
        self.client.close()