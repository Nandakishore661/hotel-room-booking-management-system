
from datetime import datetime


class Room:

    def __init__(self, connection):
        self.connection = connection

    # 1. Add Room
    def add_room(self):

        try:
            room_no = input("Enter Room Number: ")
            room_type = input("Enter Room Type: ")
            price = float(input("Enter Price Per Night: "))

            if price <= 0:
                print("Price must be greater than zero!")
                return

            cursor = self.connection.cursor()

            query = """
                INSERT INTO rooms (room_no, room_type, price)
                VALUES (%s, %s, %s)
            """

            cursor.execute(query, (room_no, room_type, price))
            self.connection.commit()

            print("Room Added Successfully!")

        except Exception as e:
            self.connection.rollback()
            print("Error Adding Room:", e)

        finally:
            if 'cursor' in locals():
                cursor.close()

    # 2. View All Rooms
    def view_rooms(self):

        cursor = self.connection.cursor()

        try:
            cursor.execute("SELECT * FROM rooms ORDER BY room_no")

            rooms = cursor.fetchall()

            print("\n========== ROOM DETAILS ==========")

            if rooms:
                print("-" * 75)
                print(f"{'ID':<8}{'Room No':<12}{'Type':<20}{'Price':<15}{'Status'}")
                print("-" * 75)

                for room in rooms:
                    print(
                        f"{room[0]:<8}"
                        f"{room[1]:<12}"
                        f"{room[2]:<20}"
                        f"{room[3]:<15}"
                        f"{room[4]}"
                    )
            else:
                print("No Rooms Found!")

        except Exception as e:
            print("Error Viewing Rooms:", e)

        finally:
            cursor.close()

    # 3. Update Room
    def update_room(self):

        try:
            room_id = int(input("Enter Room ID: "))

            room_type = input("Enter New Room Type: ")
            price = float(input("Enter New Price: "))

            if price <= 0:
                print("Price must be greater than zero!")
                return

            cursor = self.connection.cursor()

            query = """
                UPDATE rooms
                SET room_type = %s, price = %s
                WHERE room_id = %s
            """

            cursor.execute(query, (room_type, price, room_id))

            self.connection.commit()

            if cursor.rowcount > 0:
                print("Room Updated Successfully!")
            else:
                print("Room Not Found!")

        except ValueError:
            print("Please Enter Valid Room ID and Price!")

        except Exception as e:
            self.connection.rollback()
            print("Error Updating Room:", e)

        finally:
            if 'cursor' in locals():
                cursor.close()

    # 4. Delete Room
    def delete_room(self):

        try:
            room_id = int(input("Enter Room ID: "))

            cursor = self.connection.cursor()

            query = "DELETE FROM rooms WHERE room_id = %s"

            cursor.execute(query, (room_id,))

            self.connection.commit()

            if cursor.rowcount > 0:
                print("Room Deleted Successfully!")
            else:
                print("Room Not Found!")

        except ValueError:
            print("Please Enter a Valid Room ID!")

        except Exception as e:
            self.connection.rollback()
            print("Cannot Delete Room:", e)

        finally:
            if 'cursor' in locals():
                cursor.close()

    # 5. Search Room By Room Number
    def search_room(self):

        room_no = input("Enter Room Number: ")

        cursor = self.connection.cursor()

        try:
            query = """
                SELECT * FROM rooms
                WHERE room_no = %s
            """

            cursor.execute(query, (room_no,))

            room = cursor.fetchone()

            print("\n========== SEARCH ROOM ==========")

            if room:
                print("Room ID:", room[0])
                print("Room Number:", room[1])
                print("Room Type:", room[2])
                print("Price:", room[3])
                print("Status:", room[4])
            else:
                print("Room Not Found!")

        except Exception as e:
            print("Error Searching Room:", e)

        finally:
            cursor.close()

    # 6. Search Available Rooms
    def search_available_rooms(self):

        cursor = None

        try:
            check_in = input(
                "Enter Check-in Date (YYYY-MM-DD): "
            )

            check_out = input(
                "Enter Check-out Date (YYYY-MM-DD): "
            )

            check_in = datetime.strptime(
                check_in, "%Y-%m-%d"
            ).date()

            check_out = datetime.strptime(
                check_out, "%Y-%m-%d"
            ).date()

            if check_out <= check_in:
                print(
                    "Error: Check-out date must be "
                    "later than check-in date!"
                )
                return

            cursor = self.connection.cursor()

            query = """
                SELECT
                    r.room_id,
                    r.room_no,
                    r.room_type,
                    r.price,
                    r.status

                FROM rooms r

                WHERE NOT EXISTS (

                    SELECT 1
                    FROM bookings b

                    WHERE b.room_id = r.room_id

                    AND b.status IN ('Confirmed', 'Checked In')

                    AND b.check_in < %s

                    AND b.check_out > %s

                )

                ORDER BY r.room_no
            """

            cursor.execute(
                query,
                (check_out, check_in)
            )

            rooms = cursor.fetchall()

            print("\n========== AVAILABLE ROOMS ==========")

            if rooms:

                print("-" * 75)

                print(
                    f"{'ID':<8}"
                    f"{'Room No':<12}"
                    f"{'Type':<20}"
                    f"{'Price':<15}"
                    f"{'Status'}"
                )

                print("-" * 75)

                for room in rooms:

                    print(
                        f"{room[0]:<8}"
                        f"{room[1]:<12}"
                        f"{room[2]:<20}"
                        f"{room[3]:<15}"
                        f"{room[4]}"
                    )

            else:
                print(
                    "No Rooms Available for "
                    "Selected Dates!"
                )

        except ValueError:
            print(
                "Invalid Date! Please use "
                "YYYY-MM-DD format."
            )

        except Exception as e:
            print("Error Searching Available Rooms:", e)

        finally:
            if cursor:
                cursor.close()
