
class Invoice:

    def __init__(self, connection):
        self.connection = connection

    # 1. View Booking History
    def view_booking_history(self):

        cursor = None

        try:
            guest_id = int(input("Enter Guest ID: "))

            cursor = self.connection.cursor()

            query = """
                SELECT
                    b.booking_id,
                    r.room_no,
                    r.room_type,
                    b.check_in,
                    b.check_out,
                    b.total,
                    b.status
                FROM bookings b
                JOIN rooms r ON b.room_id = r.room_id
                WHERE b.guest_id = %s
                ORDER BY b.booking_id DESC
            """

            cursor.execute(query, (guest_id,))
            bookings = cursor.fetchall()

            if not bookings:
                print("\nNo Booking History Found!")
                return

            print("\n========== BOOKING HISTORY ==========")

            for booking in bookings:

                print("\nBooking ID:", booking[0])
                print("Room Number:", booking[1])
                print("Room Type:", booking[2])
                print("Check-in:", booking[3])
                print("Check-out:", booking[4])
                print("Total Amount: Rs.", booking[5])
                print("Booking Status:", booking[6])
                print("-" * 40)

        except ValueError:
            print("\nInvalid Guest ID!")

        except Exception as e:
            print("\nBooking History Error:", e)

        finally:
            if cursor:
                cursor.close()

    # 2. Generate Invoice
    def generate_invoice(self):

        cursor = None

        try:
            booking_id = int(input("Enter Booking ID: "))

            cursor = self.connection.cursor()

            query = """
                SELECT
                    b.booking_id,
                    g.name,
                    g.phone,
                    g.email,
                    r.room_no,
                    r.room_type,
                    r.price,
                    b.check_in,
                    b.check_out,
                    b.total,
                    b.status
                FROM bookings b
                JOIN guests g ON b.guest_id = g.guest_id
                JOIN rooms r ON b.room_id = r.room_id
                WHERE b.booking_id = %s
            """

            cursor.execute(query, (booking_id,))
            booking = cursor.fetchone()

            if not booking:
                print("\nBooking Not Found!")
                return

            (
                booking_id,
                guest_name,
                phone,
                email,
                room_no,
                room_type,
                room_price,
                check_in,
                check_out,
                total_amount,
                booking_status
            ) = booking

            cursor.execute(
                """
                SELECT COALESCE(SUM(amount), 0)
                FROM payments
                WHERE booking_id = %s
                AND status = 'Paid'
                """,
                (booking_id,)
            )

            paid_amount = cursor.fetchone()[0]
            balance = total_amount - paid_amount

            print("\n" + "=" * 50)
            print("              HOTEL BOOKING INVOICE")
            print("=" * 50)

            print("\nBooking ID:", booking_id)
            print("Guest Name:", guest_name)
            print("Phone:", phone)
            print("Email:", email)

            print("\n--------------- ROOM DETAILS ---------------")
            print("Room Number:", room_no)
            print("Room Type:", room_type)
            print("Room Price Per Night: Rs.", room_price)

            print("\n--------------- BOOKING DETAILS ---------------")
            print("Check-in Date:", check_in)
            print("Check-out Date:", check_out)
            print("Booking Status:", booking_status)

            print("\n--------------- PAYMENT DETAILS ---------------")
            print("Total Amount: Rs.", total_amount)
            print("Amount Paid: Rs.", paid_amount)
            print("Remaining Balance: Rs.", balance)

            print("\n" + "=" * 50)
            print("           THANK YOU FOR VISITING!")
            print("=" * 50)

        except ValueError:
            print("\nInvalid Booking ID!")

        except Exception as e:
            print("\nInvoice Generation Error:", e)

        finally:
            if cursor:
                cursor.close()
