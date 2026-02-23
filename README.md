# 🏨 Hotel Booking System (NoSQL)

This project is a Hotel Booking web application developed using Flask and MongoDB.  
It allows users to view hotel details, upload hotel images, and book rooms online.  
The main objective of this project is to understand how NoSQL databases work in real-world applications.

---

## 🚀 Technologies Used

- Python  
- Flask  
- MongoDB  
- PyMongo  
- GridFS (for image storage)  
- HTML & CSS  

---

## ✨ Features

- View list of available hotels  
- Add new hotels with image upload  
- Store hotel images inside MongoDB using GridFS  
- Book hotels with check-in and check-out dates  
- Separate collections for hotels and bookings  
- Perform CRUD operations using MongoDB  

---

## 🗃️ Database Structure

Database Name: `hotel_booking`

### Hotels Collection
Stores hotel information:
- name  
- location  
- price  
- image_id (reference to GridFS file)

### Bookings Collection
Stores customer booking details:
- hotel_id  
- name  
- checkin  
- checkout  

---

## ▶️ How to Run the Project

1. Install required dependencies:
