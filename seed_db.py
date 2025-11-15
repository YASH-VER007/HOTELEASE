from database import hotels, users
from werkzeug.security import generate_password_hash

def seed_hotels():
    sample = [
        {
            "name": "Taj Palace Luxury Suite",
            "type": "Luxury",
            "price": 8999,
            "city": "Delhi",
            "rating": 4.8,
            "amenities": ["Pool", "WiFi", "Spa"],
            "image": "assets/room-1.jpg",
            "description": "Premium luxury suite with city view.",
            "popularity": 95
        },
        {
            "name": "Royal City Elite",
            "type": "Luxury",
            "price": 9999,
            "city": "Mumbai",
            "rating": 4.7,
            "amenities": ["Pool", "WiFi", "Gym"],
            "image": "assets/room-2.jpg",
            "description": "Exclusive royal stay with high comfort.",
            "popularity": 87
        },
        {
            "name": "Family Comfort Inn",
            "type": "Family",
            "price": 5999,
            "city": "Delhi",
            "rating": 4.5,
            "amenities": ["WiFi", "Kitchenette"],
            "image": "assets/room-2.jpg",
            "description": "Spacious family suite with living area.",
            "popularity": 78
        },
        {
            "name": "Budget City Lodge",
            "type": "Budget",
            "price": 2999,
            "city": "Kanpur",
            "rating": 4.0,
            "amenities": ["WiFi"],
            "image": "assets/room-1.jpg",
            "description": "Affordable rooms for quick stays.",
            "popularity": 80
        },
        {
            "name": "Skyline Penthouse",
            "type": "Luxury",
            "price": 12999,
            "city": "Bengaluru",
            "rating": 4.9,
            "amenities": ["Pool", "WiFi", "Spa", "Bar"],
            "image": "assets/room-3.jpg",
            "description": "Top-floor penthouse with skyline view.",
            "popularity": 90
        }
    ]
    if hotels.count_documents({}) == 0:
        hotels.insert_many(sample)
        print("Seeded hotels collection.")
    else:
        print("Hotels already seeded.")

def seed_users():
    if users.count_documents({"username": "yash"}) == 0:
        users.insert_one({
            "username": "yash",
            "password": generate_password_hash("123456"),
            "preferred_type": "Luxury",
            "preferred_city": "Delhi"
        })
        print("Seeded default user: yash / 123456")
    else:
        print("User 'yash' already exists.")

if __name__ == "__main__":
    seed_hotels()
    seed_users()
