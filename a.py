from pymongo import MongoClient
import gridfs

client = MongoClient("mongodb://localhost:27017")

db = client["hotel_booking"]
fs = gridfs.GridFS(db)

hotel_data = [
    {"name": "taj hotel", "location": "mumbai", "price": 10000, "image": "i1.jpg"},
    {"name": "mayuri hotel", "location": "hyderabad", "price": 5000, "image": "i2.jpg"},
    {"name": "siddharth hotel", "location": "warangal", "price": 2000, "image": "i3.jpg"}
]

for hotel in hotel_data:
    with open(f"static/images/{hotel['image']}", "rb") as img_file:
        image_id = fs.put(img_file, filename=hotel["image"])
        db.hotels.insert_one({
            "name": hotel["name"],
            "location": hotel["location"],
            "price": hotel["price"],
            "image_id": image_id
        })

print("added successfully")
