
from datetime import datetime
from decimal import Decimal


class Booking:

    def __init__(self, connection):
        self.connection = connection

    # Check room availability
    def is_room_available(self, room_id, check_in, check_out,
                          exclude_booking_id=None):

        cursor = self.connection.cursor()

        try:
            query = """
                SELECT COUNT(*)
                FROM bookings
                WHERE room_id = %s
                AND status IN ('Confirmed', 'Checked In')
                AND check_in < %s
                AND check_out > %s
            """

            params = [room_id, check_out, check_in]

            if exclude_booking_id is not None:
                query += " AND booking_id != %s"
                params.append(exclude_booking_id)

            cursor.execute(query, tuple(params))
            count = cursor.fetchone()[0]

            return count == 0

        finally:
            cursor.close()

    # 1. Create New Booking
    def create_booking(self):

        cursor = None

        try:
            guest_id = int(input("Enter Guest ID: "))
            room_id = int(input("Enter Room ID: "))

            check_in = datetime.strptime(
                input("Enter Check-in Date (YYYY-MM-DD): "),
                "%Y-%m-%d"
            ).date()

            check_out = datetime.strptime(
                input("Enter Check-out Date (YYYY-MM-DD): "),
                "%Y-%m-%d"
            ).date()

            if check_out <= check_in:
                print("Check-out must be later than check-in!")
                return

            cursor = self.connection.cursor()

            cursor.execute(
                "SELECT guest_id FROM guests WHERE guest_id = %s",
                (guest_id,)
            )

            if not cursor.fetchone():
                print("Guest not found! Register guest first.")
                return

            cursor.execute(
                """
                SELECT price, status
                FROM rooms
                WHERE room_id = %s
                FOR UPDATE
                """,
                (room_id,)
            )

            room = cursor.fetchone()

            if not room:
                print("Room Not Found!")
                self.connection.rollback()
                return

            price, room_status = room

            if room_status != "Available":
                print("This room is not available for booking!")
                self.connection.rollback()
                return

            if not self.is_room_available(
                room_id, check_in, check_out
            ):
                print("Room already booked for these dates!")
                self.connection.rollback()
                return

            nights = (check_out - check_in).days
            total = Decimal(str(price)) * nights

            cursor.execute(
                """
                INSERT INTO bookings
                (guest_id, room_id, check_in, check_out, status, total)
                VALUES (%s, %s, %s, %s, %s, %s)
                """,
                (
                    guest_id,
                    room_id,
                    check_in,
                    check_out,
                    "Confirmed",
                    total
                )
            )

            booking_id = cursor.lastrowid
            self.connection.commit()

            print("\nBooking Created Successfully!")
            print("Booking ID:", booking_id)
            print("Guest ID:", guest_id)
            print("Room ID:", room_id)
            print("Number of Nights:", nights)
            print("Price Per Night: Rs.", price)
            print("Estimated Total: Rs.", total)

        except ValueError:
            self.connection.rollback()
            print("Invalid input! Check IDs and date format.")

        except Exception as e:
            self.connection.rollback()
            print("Booking Error:", e)

        finally:
            if cursor:
                cursor.close()

    # 2. View All Bookings
    def view_bookings(self):

        cursor = None

        try:
            cursor = self.connection.cursor()

            query = """
                SELECT
                    b.booking_id,
                    g.name,
                    r.room_no,
                    r.room_type,
                    b.check_in,
                    b.check_out,
                    b.status,
                    b.total
                FROM bookings b
                JOIN guests g ON b.guest_id = g.guest_id
                JOIN rooms r ON b.room_id = r.room_id
                ORDER BY b.booking_id DESC
            """

            cursor.execute(query)
            bookings = cursor.fetchall()

            print("\n========== BOOKING DETAILS ==========")

            if bookings:
                for booking in bookings:
                    print("-" * 60)
                    print("Booking ID:", booking[0])
                    print("Guest Name:", booking[1])
                    print("Room Number:", booking[2])
                    print("Room Type:", booking[3])
                    print("Check-in:", booking[4])
                    print("Check-out:", booking[5])
                    print("Status:", booking[6])
                    print("Total Amount: Rs.", booking[7])
            else:
                print("No Bookings Found!")

        except Exception as e:
            print("Error Viewing Bookings:", e)

        finally:
            if cursor:
                cursor.close()

    # 3. Search Booking
    def search_booking(self):

        cursor = None

        try:
            booking_id = int(input("Enter Booking ID: "))

            cursor = self.connection.cursor()

            query = """
                SELECT
                    b.booking_id,
                    g.name,
                    g.phone,
                    r.room_no,
                    r.room_type,
                    r.price,
                    b.check_in,
                    b.check_out,
                    b.status,
                    b.total
                FROM bookings b
                JOIN guests g ON b.guest_id = g.guest_id
                JOIN rooms r ON b.room_id = r.room_id
                WHERE b.booking_id = %s
            """

            cursor.execute(query, (booking_id,))
            booking = cursor.fetchone()

            if booking:
                print("\n========== BOOKING INFORMATION ==========")
                print("Booking ID:", booking[0])
                print("Guest Name:", booking[1])
                print("Phone:", booking[2])
                print("Room Number:", booking[3])
                print("Room Type:", booking[4])
                print("Price Per Night:", booking[5])
                print("Check-in:", booking[6])
                print("Check-out:", booking[7])
                print("Status:", booking[8])
                print("Total Amount: Rs.", booking[9])
            else:
                print("Booking Not Found!")

        except ValueError:
            print("Enter a Valid Booking ID!")

        except Exception as e:
            print("Error Searching Booking:", e)

        finally:
            if cursor:
                cursor.close()

    # 4. Update Booking
    def update_booking(self):

        cursor = None

        try:
            booking_id = int(input("Enter Booking ID: "))
            new_room_id = int(input("Enter New Room ID: "))

            new_check_in = datetime.strptime(
                input("Enter New Check-in Date (YYYY-MM-DD): "),
                "%Y-%m-%d"
            ).date()

            new_check_out = datetime.strptime(
                input("Enter New Check-out Date (YYYY-MM-DD): "),
                "%Y-%m-%d"
            ).date()

            if new_check_out <= new_check_in:
                print("Invalid Check-in and Check-out Dates!")
                return

            cursor = self.connection.cursor()

            cursor.execute(
                """
                SELECT status
                FROM bookings
                WHERE booking_id = %s
                FOR UPDATE
                """,
                (booking_id,)
            )

            booking = cursor.fetchone()

            if not booking:
                print("Booking Not Found!")
                self.connection.rollback()
                return

            if booking[0] != "Confirmed":
                print("Only Confirmed Bookings Can Be Updated!")
                self.connection.rollback()
                return

            cursor.execute(
                """
                SELECT price, status
                FROM rooms
                WHERE room_id = %s
                FOR UPDATE
                """,
                (new_room_id,)
            )

            room = cursor.fetchone()

            if not room:
                print("Room Not Found!")
                self.connection.rollback()
                return

            price, room_status = room

            if room_status != "Available":
                print("Selected Room Is Not Available!")
                self.connection.rollback()
                return

            if not self.is_room_available(
                new_room_id,
                new_check_in,
                new_check_out,
                booking_id
            ):
                print("Selected Room Is Already Booked!")
                self.connection.rollback()
                return

            nights = (new_check_out - new_check_in).days
            total = Decimal(str(price)) * nights

            cursor.execute(
                """
                UPDATE bookings
                SET room_id = %s,
                    check_in = %s,
                    check_out = %s,
                    total = %s
                WHERE booking_id = %s
                """,
                (
                    new_room_id,
                    new_check_in,
                    new_check_out,
                    total,
                    booking_id
                )
            )

            self.connection.commit()

            print("\nBooking Updated Successfully!")
            print("Booking ID:", booking_id)
            print("New Room ID:", new_room_id)
            print("Number of Nights:", nights)
            print("New Total Amount: Rs.", total)

        except ValueError:
            self.connection.rollback()
            print("Invalid Input! Check ID and Date Format.")

        except Exception as e:
            self.connection.rollback()
            print("Error Updating Booking:", e)

        finally:
            if cursor:
                cursor.close()

    # 5. Cancel Booking
    def cancel_booking(self):

        cursor = None

        try:
            booking_id = int(input("Enter Booking ID: "))

            cursor = self.connection.cursor()

            cursor.execute(
                """
                SELECT status
                FROM bookings
                WHERE booking_id = %s
                FOR UPDATE
                """,
                (booking_id,)
            )

            booking = cursor.fetchone()

            if not booking:
                print("Booking Not Found!")
                self.connection.rollback()
                return

            if booking[0] != "Confirmed":
                print("Only Confirmed Bookings Can Be Cancelled!")
                self.connection.rollback()
                return

            cursor.execute(
                """
                UPDATE bookings
                SET status = 'Cancelled'
                WHERE booking_id = %s
                """,
                (booking_id,)
            )

            self.connection.commit()

            print("\nBooking Cancelled Successfully!")
            print("Room Is Available for Other Reservations.")

        except ValueError:
            self.connection.rollback()
            print("Enter a Valid Booking ID!")

        except Exception as e:
            self.connection.rollback()
            print("Error Cancelling Booking:", e)

        finally:
            if cursor:
                cursor.close()

    # 6. Check-in Guest
    def check_in_guest(self):

        cursor = None

        try:
            booking_id = int(input("Enter Booking ID: "))

            cursor = self.connection.cursor()

            cursor.execute(
                """
                SELECT status
                FROM bookings
                WHERE booking_id = %s
                FOR UPDATE
                """,
                (booking_id,)
            )

            booking = cursor.fetchone()

            if not booking:
                print("Booking Not Found!")
                self.connection.rollback()
                return

            if booking[0] != "Confirmed":
                print("Only Confirmed Bookings Can Check In!")
                self.connection.rollback()
                return

            cursor.execute(
                """
                UPDATE bookings
                SET status = 'Checked In'
                WHERE booking_id = %s
                """,
                (booking_id,)
            )

            self.connection.commit()

            print("\nGuest Checked In Successfully!")
            print("Booking ID:", booking_id)
            print("Status: Checked In")

        except ValueError:
            self.connection.rollback()
            print("Enter a Valid Booking ID!")

        except Exception as e:
            self.connection.rollback()
            print("Check-in Error:", e)

        finally:
            if cursor:
                cursor.close()

    # 7. Check-out Guest
    def check_out_guest(self):

        cursor = None

        try:
            booking_id = int(input("Enter Booking ID: "))

            cursor = self.connection.cursor()

            cursor.execute(
                """
                SELECT status
                FROM bookings
                WHERE booking_id = %s
                FOR UPDATE
                """,
                (booking_id,)
            )

            booking = cursor.fetchone()

            if not booking:
                print("Booking Not Found!")
                self.connection.rollback()
                return

            if booking[0] != "Checked In":
                print("Guest Must Be Checked In Before Check-out!")
                self.connection.rollback()
                return

            cursor.execute(
                """
                UPDATE bookings
                SET status = 'Checked Out'
                WHERE booking_id = %s
                """,
                (booking_id,)
            )

            self.connection.commit()

            print("\nGuest Checked Out Successfully!")
            print("Booking ID:", booking_id)
            print("Status: Checked Out")

        except ValueError:
            self.connection.rollback()
            print("Enter a Valid Booking ID!")

        except Exception as e:
            self.connection.rollback()
            print("Check-out Error:", e)

        finally:
            if cursor:
                cursor.close()
