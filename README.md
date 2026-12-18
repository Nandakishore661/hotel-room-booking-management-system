# Hotel Room Booking Management System

## About the Project

The **Hotel Room Booking Management System** is a console-based application developed using Python Object-Oriented Programming (OOP) and MySQL. It helps manage hotel rooms, guest information, room reservations, check-in, check-out, and payment details.

The main objective of this project is to simplify hotel room management and make the booking process more organized and efficient.

## Technologies Used

- Python
- Object-Oriented Programming (OOP)
- MySQL
- MySQL Connector for Python

## Features

### Room Management
- Add new rooms
- View all rooms
- Update room details
- Delete rooms
- Search rooms
- Search available rooms

### Guest Management
- Register new guests
- View all guests
- Search guest details
- Update guest information
- Delete guest records

### Booking Management
- Create room reservations
- View all bookings
- Search booking details
- Update bookings
- Cancel bookings
- Guest check-in
- Guest check-out
- Calculate room charges
- View booking history

### Payment Management
- Record payment details
- View all payments
- Search payment records

## Database Tables

The application uses the following MySQL tables:

1. **ROOMS** – Stores room numbers, room types, prices, and status.
2. **GUESTS** – Stores guest information.
3. **BOOKINGS** – Stores reservation details, check-in dates, check-out dates, and booking status.
4. **PAYMENTS** – Stores payment amounts, payment modes, and payment status.

## Project Structure

```text
HotelBookingSystem/
│
├── main.py
├── database.py
├── room.py
├── guest.py
├── booking.py
├── payment.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/hotel-room-booking-management-system.git
```

### 2. Navigate to the Project Folder

```bash
cd hotel-room-booking-management-system
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure MySQL

- Install and start MySQL Server.
- Update the MySQL username and password in `database.py`.
- The application creates the required database and tables during initialization.

### 7. Run the Application

```bash
python main.py
```

## Booking Calculation Example

Room Type: Deluxe

Price per Night: ₹3,000

Number of Nights: 2

**Total Room Charges = ₹3,000 × 2 = ₹6,000**

## Booking Conditions

- Check-out date must be later than check-in date.
- A room cannot have overlapping confirmed bookings.
- Cancelled bookings do not block room availability.
- Room availability is managed according to booking status.

## Project Objective

This project demonstrates Python OOP concepts, MySQL database connectivity, CRUD operations, SQL queries, and real-world hotel reservation management.

## Author

**H Nanda Kishore**

## License

This project is created for educational and learning purposes.
