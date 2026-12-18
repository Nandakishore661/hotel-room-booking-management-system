
class Guest:

    def __init__(self, connection):
        self.connection = connection

    # 1. Register Guest
    def register_guest(self):

        name = input("Enter Guest Name: ")
        phone = input("Enter Phone Number: ")
        email = input("Enter Email: ")
        address = input("Enter Address: ")

        cursor = self.connection.cursor()

        query = """
            INSERT INTO guests (name, phone, email, address)
            VALUES (%s, %s, %s, %s)
        """

        try:
            cursor.execute(query, (name, phone, email, address))
            self.connection.commit()

            print("Guest Registered Successfully!")
            print("Guest ID:", cursor.lastrowid)

        except Exception as e:
            self.connection.rollback()
            print("Error:", e)

        finally:
            cursor.close()

    # 2. View All Guests
    def view_guests(self):

        cursor = self.connection.cursor()

        cursor.execute("SELECT * FROM guests")

        guests = cursor.fetchall()

        print("\n========== GUEST DETAILS ==========")

        if guests:
            for guest in guests:
                print(guest)
        else:
            print("No Guests Found!")

        cursor.close()

    # 3. Search Guest
    def search_guest(self):

        guest_id = input("Enter Guest ID: ")

        cursor = self.connection.cursor()

        query = "SELECT * FROM guests WHERE guest_id = %s"

        cursor.execute(query, (guest_id,))

        guest = cursor.fetchone()

        if guest:
            print("\nGuest Details:")
            print(guest)
        else:
            print("Guest Not Found!")

        cursor.close()

    # 4. Update Guest
    def update_guest(self):

        guest_id = input("Enter Guest ID: ")

        name = input("Enter New Name: ")
        phone = input("Enter New Phone: ")
        email = input("Enter New Email: ")
        address = input("Enter New Address: ")

        cursor = self.connection.cursor()

        query = """
            UPDATE guests
            SET name = %s,
                phone = %s,
                email = %s,
                address = %s
            WHERE guest_id = %s
        """

        try:
            cursor.execute(
                query,
                (name, phone, email, address, guest_id)
            )

            self.connection.commit()

            if cursor.rowcount > 0:
                print("Guest Updated Successfully!")
            else:
                print("Guest Not Found!")

        except Exception as e:
            self.connection.rollback()
            print("Error:", e)

        finally:
            cursor.close()

    # 5. Delete Guest
    def delete_guest(self):

        guest_id = input("Enter Guest ID: ")

        cursor = self.connection.cursor()

        query = "DELETE FROM guests WHERE guest_id = %s"

        try:
            cursor.execute(query, (guest_id,))
            self.connection.commit()

            if cursor.rowcount > 0:
                print("Guest Deleted Successfully!")
            else:
                print("Guest Not Found!")

        except Exception as e:
            self.connection.rollback()
            print("Cannot Delete Guest:", e)

        finally:
            cursor.close()
