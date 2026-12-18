import mysql.connector
from mysql.connector import Error

class Database:
    def __init__(self):
        self.connection = None
    
    def connect(self):
        try:
            self.connection = mysql.connector.connect(
                user = "root",
                password = "Nanda@2004",
                host = "localhost"
            )
            if self.connection.is_connected():
                print("MYsql server connected successfully!")
        except Error as e:
            print("database connection error:", e)
    
    def create_database(self):
        cursor = self.connection.cursor()
        cursor.execute(
            "CREATE DATABASE IF NOT EXISTS hotel_booking_db"
        )
        cursor.execute("USE hotel_booking_db")
        print("database created successfully!")
        cursor.close()
    
    def create_tables(self):  
        cursor = self.connection.cursor()
        
        
        # ROOMS TABLE 
        cursor.execute("""
                       CREATE TABLE IF NOT EXISTS rooms (
                           room_id int primary key auto_increment,
                           room_no varchar(10) unique not null,
                           room_type varchar(50) not null,
                           price Decimal(10,2) not null,
                           status varchar(20) default 'avaliable')""")
        
        
        #GUESTS TABLE
        cursor.execute("""
                       create table if not exists guests(
                           guest_id int primary key auto_increment,
                           name varchar(100) not null,
                           phone varchar(15) not null,
                           email varchar(100),
                           address varchar(255))""")
        
        #Booking table
        cursor.execute("""
                       create table if not exists bookings(
                           booking_id int primary key auto_increment,
                           guest_id int not null , 
                           room_id INT NOT NULL,
                           check_in DATE NOT NULL,
                           check_out DATE NOT NULL,
                           status VARCHAR(20) DEFAULT 'Confirmed',
                           total DECIMAL(10,2) DEFAULT 0,
                           FOREIGN KEY (guest_id)
                           REFERENCES guests(guest_id),

                           FOREIGN KEY (room_id)
                           REFERENCES rooms(room_id),
 
                           CHECK (check_out > check_in))""")
        
        # PAYMENTS TABLE
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS payments (
                payment_id INT PRIMARY KEY AUTO_INCREMENT,
                booking_id INT NOT NULL,
                amount DECIMAL(10,2) NOT NULL,
                payment_mode VARCHAR(30),
                status VARCHAR(20) DEFAULT 'Pending',

                FOREIGN KEY (booking_id)
                REFERENCES bookings(booking_id)
            )
        """)
        
        
        self.connection.commit()
        print("All tables created successfully!")
        
        cursor.close()
    
    
    def insert_sample_rooms(self):

        cursor = self.connection.cursor()

        rooms = [
            ("101", "Single", 1500),
            ("102", "Double", 2000),
            ("103", "Deluxe", 3000),
            ("104", "Suite", 5000),
            ("105", "Deluxe", 3000)
        ]

        query = """
            INSERT IGNORE INTO rooms
            (room_no, room_type, price)
            VALUES (%s, %s, %s)
        """

        cursor.executemany(query, rooms)

        self.connection.commit()

        print("Sample Rooms Inserted Successfully!")

        cursor.close()

    def close(self):

        if self.connection and self.connection.is_connected():
            self.connection.close()
            print("Database Connection Closed!")
        
        