from pymongo import MongoClient
import os

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
DB_NAME = os.getenv("DB_NAME", "hotel_db")

client = MongoClient(MONGO_URI)
db = client[DB_NAME]

hotels = db["hotels"]
users = db["users"]
bookings = db["bookings"]
