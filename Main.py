import csv
def add_study_session():

    date = input("Enter date: ")
    subject = input("Enter subject: ")
    topic = input("Enter topic: ")

    while True:
        try:
            hours = float(input("Enter study hours: "))

            if hours <= 0:
                print("Hours must be greater than 0.")
            else:
                break

        except ValueError:
            print("Please enter a valid number.")

    with open("study_sessions.csv", "a", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([date, subject, topic, hours])

    print("Study session added successfully!")

def view_study_sessions():

    try:
        with open("study_sessions.csv", "r") as file:

            reader = csv.reader(file)

            print("\nSTUDY SESSIONS")
            print("-" * 50)

            for row in reader:
                print(row)

    except FileNotFoundError:
        print("No study sessions found.")