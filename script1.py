#Appointment Node
class Appointment:
    def __init__(self, appointment_id, client_name, service, date, time):
        self.appointment_id = appointment_id
        self.client_name = client_name
        self.service = service
        self.date = date
        self.time = time
        self.next = None

#Linked list for the manager
class SalonManager:
    def __init__(self):
        self.head = None

        #Stack for history
        self.history = []

        self.next_id = 1

    def add_appointment(self, client_name, service, date, time):

        appointment_id = self.next_id
        self.next_id += 1

        new_appointment = Appointment(
            appointment_id,
            client_name,
            service,
            date,
            time,
        )
        if self.head is None:
            self.head = new_appointment
        else:
            temp = self.head

            while temp.next:

                temp = temp.next

            temp.next = new_appointment

        self.history.append(
            f"Added appointment ID: {appointment_id}")

        print(f"Appointment added successfully Id: {appointment_id}")

    def display_appointment(self):

        if self.head is None:
            print("No appointment")
            return

        temp = self.head

        print("\n=== Appointments ===")

        while temp:
            print(f"Appointment ID: {temp.appointment_id}")
            print(f"Client Name: {temp.client_name}")
            print(f"Service: {temp.service}")
            print(f"Date: {temp.date}")
            print(f"Time: {temp.time}")

            temp = temp.next

    def edit_appointments(self, appointment_id):

        temp = self.head

        while temp:

            if temp.appointment_id == appointment_id:

                temp.client_name = input("Enter new client name: ")
                temp.service = input("Enter new client name: ")
                temp.date = input("Enter new client name: ")
                temp.time = input("Enter new client name: ")

                self.history.append(
                    f"Edited appointment ID: {appointment_id}"
                )

            print(f"'Appointment updated successfully!")
            temp = temp.next

        print("Appointment not found.")

    def delete_appointment(self, appointment_id):

        if self.head is None:
            print("No appointments available")
            return

        temp = self.head
        prev = None

        if temp and temp.appointment_id == appointment_id:
            self.head = temp.next

            self.history.append(
                f"Deleted appointment ID: {appointment_id}")

            print(f"Appointment deleted successfully!")
            return

        while temp and temp.appointment_id != appointment_id:
            prev = temp
            temp = temp.next

        if temp is None:
            print("Appointment not found.")
            return

        prev.next = temp.next

        self.history.append(
            f"Deleted appointment ID: {appointment_id}"
        )

        print(f"Appointment deleted successfully!")

    def show_history(self):

        if not self.history:
            print("No history available")
            return

        print("\n=== Action History ===")

        for action in reversed(self.history):
            print(action)

def main():

    salon = SalonManager()

    while True:

        print("\n====== Salon Manager ======")
        print("1. Add appointment")
        print("2. Display appointments")
        print("3. Edit appointments")
        print("4. Delete appointments")
        print("5. Show history")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":

            client_name = input("Enter client name: ")
            service = input("Enter service: ")
            date = input("Enter date: ")
            time = input("Enter time: ")

            salon.add_appointment(client_name,
                                    service,
                                    date,
                                    time
                                  )
        elif choice == "2":

            salon.display_appointment()

        elif choice == "3":

            appointment_id = int(input("Enter appointment ID to edit: "))

            salon.edit_appointments(appointment_id)

        elif choice == "4":

            appointment_id = int(input("Enter appointment ID to delete: "))

            salon.delete_appointment(appointment_id)

        elif choice == "5":

            salon.show_history()

        elif choice == "6":

            print("Exiting Program....")
            print("Thank you for using The Salon Manager!")
            break

        else:

            print("Invalid choice.Try again.")

if __name__ == "__main__":
    main()