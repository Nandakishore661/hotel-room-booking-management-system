
class Payment:

    def __init__(self, connection):
        self.connection = connection

    # 1. Record Payment
    def record_payment(self):

        cursor = None

        try:
            booking_id = int(input("Enter Booking ID: "))

            cursor = self.connection.cursor()

            # Get booking details
            cursor.execute(
                """
                SELECT total, status
                FROM bookings
                WHERE booking_id = %s
                """,
                (booking_id,)
            )

            booking = cursor.fetchone()

            if not booking:
                print("Booking Not Found!")
                return

            total_amount, booking_status = booking

            if booking_status == "Cancelled":
                print("Cannot Accept Payment for Cancelled Booking!")
                return

            # Calculate previous payments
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

            print("\n========== PAYMENT DETAILS ==========")
            print("Booking ID:", booking_id)
            print("Total Amount: Rs.", total_amount)
            print("Already Paid: Rs.", paid_amount)
            print("Balance Amount: Rs.", balance)

            if balance <= 0:
                print("Payment Already Completed!")
                return

            amount = float(input("Enter Payment Amount: Rs."))

            if amount <= 0:
                print("Payment Amount Must Be Greater Than Zero!")
                return

            if amount > float(balance):
                print("Payment Cannot Exceed Balance Amount!")
                return

            print("\nSelect Payment Mode")
            print("1. Cash")
            print("2. UPI")
            print("3. Card")

            choice = input("Enter Payment Choice: ")

            modes = {
                "1": "Cash",
                "2": "UPI",
                "3": "Card"
            }

            if choice not in modes:
                print("Invalid Payment Mode!")
                return

            payment_mode = modes[choice]

            cursor.execute(
                """
                INSERT INTO payments
                (booking_id, amount, payment_mode, status)
                VALUES (%s, %s, %s, %s)
                """,
                (
                    booking_id,
                    amount,
                    payment_mode,
                    "Paid"
                )
            )

            payment_id = cursor.lastrowid

            self.connection.commit()

            print("\nPayment Recorded Successfully!")
            print("Payment ID:", payment_id)
            print("Booking ID:", booking_id)
            print("Amount Paid: Rs.", amount)
            print("Payment Mode:", payment_mode)
            print("Payment Status: Paid")
            print("Remaining Balance: Rs.", balance - amount)

        except ValueError:
            self.connection.rollback()
            print("Enter Valid Numeric Values!")

        except Exception as e:
            self.connection.rollback()
            print("Payment Error:", e)

        finally:
            if cursor:
                cursor.close()

    # 2. View All Payments
    def view_payments(self):

        cursor = None

        try:
            cursor = self.connection.cursor()

            query = """
                SELECT
                    p.payment_id,
                    p.booking_id,
                    g.name,
                    p.amount,
                    p.payment_mode,
                    p.status
                FROM payments p
                JOIN bookings b
                    ON p.booking_id = b.booking_id
                JOIN guests g
                    ON b.guest_id = g.guest_id
                ORDER BY p.payment_id DESC
            """

            cursor.execute(query)

            payments = cursor.fetchall()

            print("\n========== PAYMENT HISTORY ==========")

            if payments:
                for payment in payments:
                    print("-" * 50)
                    print("Payment ID:", payment[0])
                    print("Booking ID:", payment[1])
                    print("Guest Name:", payment[2])
                    print("Amount: Rs.", payment[3])
                    print("Payment Mode:", payment[4])
                    print("Status:", payment[5])
            else:
                print("No Payment Records Found!")

        except Exception as e:
            print("Error Viewing Payments:", e)

        finally:
            if cursor:
                cursor.close()

    # 3. Search Payment
    def search_payment(self):

        cursor = None

        try:
            payment_id = int(input("Enter Payment ID: "))

            cursor = self.connection.cursor()

            cursor.execute(
                """
                SELECT
                    payment_id,
                    booking_id,
                    amount,
                    payment_mode,
                    status
                FROM payments
                WHERE payment_id = %s
                """,
                (payment_id,)
            )

            payment = cursor.fetchone()

            if payment:
                print("\n========== PAYMENT DETAILS ==========")
                print("Payment ID:", payment[0])
                print("Booking ID:", payment[1])
                print("Amount: Rs.", payment[2])
                print("Payment Mode:", payment[3])
                print("Payment Status:", payment[4])
            else:
                print("Payment Not Found!")

        except ValueError:
            print("Enter a Valid Payment ID!")

        except Exception as e:
            print("Error Searching Payment:", e)

        finally:
            if cursor:
                cursor.close()
