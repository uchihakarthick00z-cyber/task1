
class Event:
    def __init__(self):
        self.file = "events.txt"

    def add_event(self):
        event_id = input("Enter Event ID: ")
        name = input("Enter Event Name: ")
        date = input("Enter Date: ")
        time = input("Enter the time: ")
        venue = input("Enter the venue: ")
        seats = int(input("Seats available: "))
        fees = float(input("Enter the fees of EVENT: "))

        with open(self.file, "a") as f:
            f.write(f"{event_id}|{name}|{date}|{time}|{venue}|{seats}|{fees}\n")

        print("Event added successfully!")

    def display_events(self):
        try:
            with open(self.file, "r") as f:
                print("\nAVAILABLE EVENTS")

                for line in f:
                    data = line.strip().split("|")

                    if len(data) == 7:
                        print("ID:", data[0])
                        print("Name:", data[1])
                        print("Date:", data[2])
                        print("Time:", data[3])
                        print("Venue:", data[4])
                        print("Seats:", data[5])
                        print("Fees:", data[6])

        except FileNotFoundError:
            print("No events available!")


class Registration(Event):
    def __init__(self):
        super().__init__()
        self.reg_file = "registrations.txt"
        self.wait_file = "waiting.txt"

    def update_seats(self, event_id, change):
        records = []

        with open(self.file, "r") as f:
            for line in f:
                data = line.strip().split("|")

                if data[0] == event_id:
                    data[5] = str(int(data[5]) + change)

                records.append("|".join(data) + "\n")

        with open(self.file, "w") as f:
            f.writelines(records)

    def register(self):
        event_id = input("Enter Event ID: ")

        event_found = False
        seats = 0

        try:
            with open(self.file, "r") as f:
                for line in f:
                    data = line.strip().split("|")

                    if data[0] == event_id:
                        event_found = True
                        seats = int(data[5])
                        break

        except FileNotFoundError:
            print("No events available!")
            return

        if not event_found:
            print("Event not found!")
            return

        name = input("Enter Participant Name: ")
        regno = input("Enter Register Number: ")

        if seats > 0:
            with open(self.reg_file, "a") as f:
                f.write(f"{event_id}|{name}|{regno}\n")

            self.update_seats(event_id, -1)
            print("Registration successful!")

        else:
            with open(self.wait_file, "a") as f:
                f.write(f"{event_id}|{name}|{regno}\n")

            print("Seats are full!")
            print("Added to waiting list!")

    def display_registrations(self):
        try:
            with open(self.reg_file, "r") as f:
                print("\nREGISTRATIONS")

                for line in f:
                    print(line.strip())

        except FileNotFoundError:
            print("No registrations found!")

    def display_waiting(self):
        try:
            with open(self.wait_file, "r") as f:
                print("\nWAITING LIST")

                for line in f:
                    print(line.strip())

        except FileNotFoundError:
            print("No waiting participants!")

    def cancel_registration(self):
        regno = input("Enter Register Number to cancel: ")

        records = []
        found = False
        event_id = ""

        try:
            with open(self.reg_file, "r") as f:
                for line in f:
                    data = line.strip().split("|")

                    if data[2] == regno and not found:
                        found = True
                        event_id = data[0]
                    else:
                        records.append(line)

            if found:
                waiting = []
                promoted = False

                try:
                    with open(self.wait_file, "r") as f:
                        for line in f:
                            data = line.strip().split("|")

                            if data[0] == event_id and not promoted:
                                records.append(line)
                                promoted = True
                            else:
                                waiting.append(line)

                except FileNotFoundError:
                    pass

                with open(self.reg_file, "w") as f:
                    f.writelines(records)

                with open(self.wait_file, "w") as f:
                    f.writelines(waiting)

                if promoted:
                    print("Registration cancelled!")
                    print("Waiting participant moved to registered!")

                else:
                    self.update_seats(event_id, 1)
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
    print("5. Cancel Registration")
    print("6. Display Waiting List")
    print("7. Exit")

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
        obj.display_waiting()

    elif choice == "7":
        print("Thank you!!!")
        break

    else:
        print("Invalid choice!")
