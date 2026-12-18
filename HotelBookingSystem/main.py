
from database import Database
from room import Room
from guest import Guest
from booking import Booking
from payment import Payment
from invoice import Invoice


class HotelBookingSystem:

    def __init__(self):

        self.db = Database()
        self.db.connect()

        self.room = None
        self.guest = None
        self.booking = None
        self.payment = None
        self.invoice = None

    # Initialize Application
    def initialize(self):

        if not self.db.connection or not self.db.connection.is_connected():
            print("Database Connection Failed!")
            return False

        try:
            self.db.create_database()
            self.db.create_tables()

            # Initialize Management Modules
            self.room = Room(self.db.connection)
            self.guest = Guest(self.db.connection)
            self.booking = Booking(self.db.connection)
            self.payment = Payment(self.db.connection)
            self.invoice = Invoice(self.db.connection)

            print("\nHotel Booking System Initialized Successfully!")

            return True

        except Exception as e:
            print("Initialization Error:", e)
            return False

    # Display Main Menu
    def display_menu(self):

        print("\n" + "=" * 50)
        print("       HOTEL ROOM BOOKING MANAGEMENT")
        print("=" * 50)

        print("\n--- ROOM MANAGEMENT ---")
        print("1. Add Room")
        print("2. View All Rooms")
        print("3. Update Room")
        print("4. Delete Room")
        print("5. Search Room")
        print("6. Search Available Rooms")

        print("\n--- GUEST MANAGEMENT ---")
        print("7. Register Guest")
        print("8. View All Guests")
        print("9. Search Guest")
        print("10. Update Guest")
        print("11. Delete Guest")

        print("\n--- BOOKING MANAGEMENT ---")
        print("12. Create Booking")
        print("13. View All Bookings")
        print("14. Search Booking")
        print("15. Update Booking")
        print("16. Cancel Booking")
        print("17. Check-in Guest")
        print("18. Check-out Guest")
        print("19. View Booking History")

        print("\n--- PAYMENT MANAGEMENT ---")
        print("20. Record Payment")
        print("21. View All Payments")
        print("22. Search Payment")

        print("\n23. Exit")

        print("=" * 50)

    # Run Application
    def run(self):

        if not self.initialize():
            self.db.close()
            return

        try:

            while True:

                self.display_menu()

                choice = input("\nEnter Your Choice: ").strip()

                # ROOM MANAGEMENT

                if choice == "1":
                    self.room.add_room()

                elif choice == "2":
                    self.room.view_rooms()

                elif choice == "3":
                    self.room.update_room()

                elif choice == "4":
                    self.room.delete_room()

                elif choice == "5":
                    self.room.search_room()

                elif choice == "6":
                    self.room.search_available_rooms()

                # GUEST MANAGEMENT

                elif choice == "7":
                    self.guest.register_guest()

                elif choice == "8":
                    self.guest.view_guests()

                elif choice == "9":
                    self.guest.search_guest()

                elif choice == "10":
                    self.guest.update_guest()

                elif choice == "11":
                    self.guest.delete_guest()

                # BOOKING MANAGEMENT

                elif choice == "12":
                    self.booking.create_booking()

                elif choice == "13":
                    self.booking.view_bookings()

                elif choice == "14":
                    self.booking.search_booking()

                elif choice == "15":
                    self.booking.update_booking()

                elif choice == "16":
                    self.booking.cancel_booking()

                elif choice == "17":
                    self.booking.check_in_guest()

                elif choice == "18":
                    self.booking.check_out_guest()

                elif choice == "19":
                    self.invoice.view_booking_history()

                # PAYMENT MANAGEMENT

                elif choice == "20":
                    self.payment.record_payment()

                elif choice == "21":
                    self.payment.view_payments()

                elif choice == "22":
                    self.payment.search_payment()

                # EXIT

                elif choice == "23":
                    print("\nThank You for Using Hotel Booking System!")
                    break

                else:
                    print("\nInvalid Choice! Please Select 1-23.")

        except KeyboardInterrupt:
            print("\n\nApplication Interrupted!")

        except Exception as e:
            print("\nApplication Error:", e)

        finally:
            self.db.close()


# Main Program

if __name__ == "__main__":

    hotel = HotelBookingSystem()
    hotel.run()
