
class Event:
    def __init__(self):
        self.file = "events.txt"

    def add_event(self):
        event_id = input("Enter Event ID: ")
        name = input("Enter Event Name: ")
        date = input("Enter Date: ")
        time = int("Enter the time:")
        venue = input("Enter the venue:")
        seats = int(input("Seates available:"))
        fees = float(input("Enter the fees of EVENT:"))

        with open(self.file, "a") as f:
            f.write(f"{event_id}|\n{name}|\n{date}|\n{time}|\n{venue}|\n{seats}|\n{fees}\n")

        print("Event added successfully!")

    def display_events(self):
        try:
            with open(self.file, "r") as f:
                print("\nAVAILABLE EVENTS")
                for line in f:
                    data = line.strip().split("|")
                    print("ID:", data[0])
                    print("Name:", data[1])
                    print("Date:", data[2])
                    print("TIME:",data[3])
                    print("venue:",data[4])
                    print("Seatss:",data[5])
                    print("fees:",data[6])  

        except FileNotFoundError:
            print("No events available!")


class Registration(Event):
    def __init__(self):
        super().__init__()
        self.reg_file = "registrations.txt"

    def register(self):
        event_id = input("Enter Event ID: ")
        name = input("Enter Participant Name: ")
        regno = input("Enter Register Number: ")

        with open(self.reg_file, "a") as f:
            f.write(f"{event_id}|{name}|{regno}\n")

        print("Registration successful!")
        if event_id not in events:
            print("Event not found")
        

    def display_registrations(self):
        try:
            with open(self.reg_file, "r") as f:
                print("\nREGISTRATIONS")
                for line in f:
                    print(line.strip())
        except FileNotFoundError:
            print("No registrations found!")

    def cancel_registration(self):
        regno = input("Enter Register Number to cancel: ")

    records = []
    found = False

    try:
        with open(self.reg_file, "r") as f:
            for line in f:
                data = line.strip().split("|")

                if data[2] == regno:
                    found = True
                else:
                    records.append(line)

        if found:
            with open(self.reg_file, "w") as f:
                for line in records:
                    f.write(line)

            print("Registration cancelled successfully!")
        else:
            print("Register Number not found!")

    except FileNotFoundError:
        print("No registrations found!")

obj = Registration()

while True:
    print("\n1. Add Event")
    print("2. Display Events")
    print("3. Register Participant")
    print("4. Display Registrations")
    print("5.cancel registration:")
    print("6.Thankyou!!!")
    print("7.Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        obj.add_event()

    elif choice == "2":
        obj.display_events()

    elif choice == "3":
        obj.register()

    elif choice == "4":
        obj.display_registrations()

    elif choice == "5":
        obj.cancel_registration()

    elif choice == "6":
        print("Thank you!!!")
        break

    else:
        print("Invalid choice!")
